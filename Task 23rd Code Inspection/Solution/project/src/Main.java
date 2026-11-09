import java.util.logging.Level;
import java.util.logging.Logger;

public class Main {

    private static final Logger logger =
            Logger.getLogger(Main.class.getName());

    private static void processOrder(OrderService service, String title, double price, int quantity) {
        try {
            double total = service.calculateTotal(price, quantity);
            DebugHelper.printOrder(title, price, quantity, total);
        } catch (IllegalArgumentException e) {
            logger.log(Level.SEVERE, "Не удалось обработать заказ: " + title, e);
            DebugHelper.printError(title, e.getMessage());
        } catch (RuntimeException e) {
            logger.log(Level.SEVERE, "Непредвиденная ошибка при обработке заказа: " + title, e);
            DebugHelper.printError(title, "внутренняя ошибка, подробности в журнале");
        }
    }

    private static void runScenario(OrderService service, int number, String name,
                                    String title, double price, int quantity) {
        if (number > 1) {
            System.out.println();
        }
        System.out.println(number + ". " + name);
        processOrder(service, title, price, quantity);
    }

    public static void main(String[] args) {
        OrderService service = new OrderService();

        runScenario(service, 1, "Корректный заказ", "Nike Air Zoom Pegasus 41", 13990, 2);
        runScenario(service, 2, "Нулевая стоимость", "Adidas Adizero SL2", 0, 1);
        runScenario(service, 3, "Отрицательная стоимость", "New Balance 550", -10990, 1);
        runScenario(service, 4, "Нулевое количество", "Nike LeBron XXI", 18990, 0);
        runScenario(service, 5, "Отрицательное количество", "Under Armour Curry 12", 16990, -3);
        runScenario(service, 6, "Заказ с большим количеством товаров", "New Balance 550", 10990, 250);
        runScenario(service, 7, "Стоимость не число (NaN)", "Nike Air Zoom Pegasus 41", Double.NaN, 1);
        runScenario(service, 8, "Бесконечная стоимость", "Adidas Adizero SL2", Double.POSITIVE_INFINITY, 1);
    }
}
