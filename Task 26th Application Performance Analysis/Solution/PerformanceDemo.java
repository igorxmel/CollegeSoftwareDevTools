import java.util.ArrayList;
import java.util.Arrays;
import java.util.Objects;
import java.util.function.LongSupplier;

public class PerformanceDemo {
    private static volatile long checksum;
    private static volatile Object liveCollection;

    public static void main(String[] args) {
        int[] numbers = new int[100_000];
        Arrays.setAll(numbers, i -> 53 + 7 * i);
        int target = numbers[86_742];
        int n = 936_241;

        for (int i = 0; i < 12; i++) {
            checksum = loop(1_000_000) + sumLoop(n) + sumFormula(n) + linear(numbers, target)
                    + binary(numbers, target) + twoPass(numbers) + onePass(numbers);
        }
        for (int i = 1; i <= 3; i++) measure("Цикл 1 000 000, запуск " + i, 1, () -> loop(1_000_000));

        same(sumLoop(n), sumFormula(n));
        measure("Сумма циклом", 30, () -> sumLoop(n));
        measure("Сумма по формуле", 100_000, () -> sumFormula(n));

        memory(100_000);
        memory(500_000);

        same(linear(numbers, target), binary(numbers, target));
        measure("Линейный поиск", 100, () -> linear(numbers, target));
        measure("Бинарный поиск", 100_000, () -> binary(numbers, target));

        same(twoPass(numbers), onePass(numbers));
        measure("Склад, два прохода", 100, () -> twoPass(numbers));
        measure("Склад, один проход", 100, () -> onePass(numbers));
    }

    private static void measure(String label, int runs, LongSupplier operation) {
        long start = System.nanoTime();
        long result = 0;
        for (int i = 0; i < runs; i++) {
            result = operation.getAsLong();
            checksum = result;
        }
        double ns = (System.nanoTime() - start) / (double) runs;
        System.out.printf(java.util.Locale.ROOT, "%s | %d | %.2f ns | %.6f ms | %d%n",
                label, runs, ns, ns / 1_000_000, result);
    }

    private static long loop(int count) {
        long result = 0;
        for (int i = 0; i < count; i++) result += (i * 37L + 17) % 101;
        return result;
    }

    private static long sumLoop(int n) {
        long result = 0;
        for (int i = 0; i <= n; i++) result += i;
        return result;
    }

    private static long sumFormula(int n) {
        return (long) n * (n + 1L) / 2;
    }

    private static void memory(int count) {
        Runtime runtime = Runtime.getRuntime();
        long before = runtime.totalMemory() - runtime.freeMemory();
        var labels = new ArrayList<String>(count);
        for (int i = 0; i < count; i++) labels.add("DS-STORE-" + (170_000 + i));
        liveCollection = labels;
        long after = runtime.totalMemory() - runtime.freeMemory();
        System.out.printf("Память | %d | %d bytes | %d bytes | %d bytes%n", count, before, after, after - before);
        liveCollection = null;
    }

    private static int linear(int[] numbers, int target) {
        for (int i = 0; i < numbers.length; i++) if (numbers[i] == target) return i;
        return -1;
    }

    private static int binary(int[] numbers, int target) {
        int low = 0;
        int high = numbers.length - 1;
        while (low <= high) {
            int middle = low + (high - low) / 2;
            if (numbers[middle] == target) return middle;
            if (numbers[middle] < target) low = middle + 1;
            else high = middle - 1;
        }
        return -1;
    }

    private static long twoPass(int[] numbers) {
        long sum = 0;
        for (int value : numbers) if (value >= 257_000 && value <= 530_000) sum += value;
        long count = 0;
        for (int value : numbers) if (value >= 257_000 && value <= 530_000) count++;
        return sum + count;
    }

    private static long onePass(int[] numbers) {
        long sum = 0;
        long count = 0;
        for (int value : numbers) {
            if (value >= 257_000 && value <= 530_000) {
                sum += value;
                count++;
            }
        }
        return sum + count;
    }

    private static void same(long first, long second) {
        if (first != second) throw new IllegalStateException("Результаты не совпали");
    }
}