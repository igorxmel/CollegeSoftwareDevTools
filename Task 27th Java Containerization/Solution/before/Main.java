import java.math.BigDecimal;

public class Main {
    public static void main(String[] args) {
        BigDecimal unitPrice = new BigDecimal("6490");
        int quantity = 2;
        BigDecimal total = calculateTotal(unitPrice, quantity);
        BigDecimal discount = calculateDiscount(total, new BigDecimal("0.10"));
        System.out.println("Dream Sneakers");
        System.out.println("Subtotal: " + total.toPlainString() + " RUB");
        System.out.println("Discount: " + discount.toPlainString() + " RUB");
    }

    private static BigDecimal calculateTotal(BigDecimal unitPrice, int quantity) {
        return unitPrice.multiply(BigDecimal.valueOf(quantity));
    }

    private static BigDecimal calculateDiscount(BigDecimal total, BigDecimal rate) {
        return total.multiply(rate);
    }
}
