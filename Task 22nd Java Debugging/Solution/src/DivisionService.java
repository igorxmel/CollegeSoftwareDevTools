public class DivisionService {

    public static double divide(double a, double b) {
        if (b == 0) {
            throw new IllegalArgumentException(
                    "Делитель не может быть равен нулю");
        }
        return a / b;
    }

    public static void main(String[] args) {
        try {
            System.out.println(divide(10, 2));
            System.out.println(divide(10, 0));
        } catch (IllegalArgumentException e) {
            System.out.println("Ошибка: " + e.getMessage());
        }
    }
}
