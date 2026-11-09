public class StudentServiceDemo {

    private static void check(StudentService service, String title, int[] grades) {
        System.out.println(title);
        try {
            System.out.println("Средний балл: " + service.calculateAverage(grades));
        } catch (IllegalArgumentException e) {
            System.out.println("Ошибка: " + e.getMessage());
        }
    }

    public static void main(String[] args) {
        StudentService service = new StudentService();

        check(service, "1. Обычные оценки", new int[]{5, 4, 3});
        check(service, "2. Дробное среднее", new int[]{5, 4});
        check(service, "3. Нижняя граница", new int[]{2, 2, 2});
        check(service, "4. Верхняя граница", new int[]{5, 5});
        check(service, "5. Массив null", null);
        check(service, "6. Пустой массив", new int[]{});
        check(service, "7. Оценка ниже диапазона", new int[]{1, 3});
        check(service, "8. Оценка выше диапазона", new int[]{3, 6});

        service.printStudentName("Холкин Егор");
    }
}
