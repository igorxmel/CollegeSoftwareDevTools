package ru.college.pickup;

public class Main {
    private static final int UNIT_PRICE = 6490;
    private static final int FREE_DELIVERY_FROM = 12000;
    private static final int DELIVERY_COST = 450;

    public static void main(String[] args) {
        int quantity = 2;
        if (args.length > 0) {
            try {
                quantity = Integer.parseInt(args[0]);
                if (quantity < 1 || quantity > 20 || args.length != 1) throw new NumberFormatException();
            } catch (NumberFormatException e) {
                System.err.println("Укажите одно количество пар от 1 до 20.");
                System.exit(1);
            }
        }
        int subtotal = quantity * UNIT_PRICE;
        int delivery = subtotal >= FREE_DELIVERY_FROM ? 0 : DELIVERY_COST;
        System.out.printf("Dream Sneakers%nUrban Classic: %d пар.%nТовары: %d руб.%nДоставка: %d руб.%nИтого: %d руб.%n",
                quantity, subtotal, delivery, subtotal + delivery);
    }
}