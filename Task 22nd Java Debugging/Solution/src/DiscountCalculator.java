public class DiscountCalculator {

    public static double calculateTotal(
            double price, int quantity, double discount) {
        double total = price * quantity;
        double discountAmount = total * discount;
        double result = total - discountAmount;
        return result;
    }

    public static void main(String[] args) {
        double price = 2000;
        int quantity = 3;
        double discount = 0.10;
        double result = calculateTotal(price, quantity, discount);
        System.out.println("Итоговая стоимость: " + result);
    }
}
