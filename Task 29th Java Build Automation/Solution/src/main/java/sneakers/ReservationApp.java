package sneakers;

import java.util.HashSet;
import java.util.List;

public class ReservationApp {
    public static void main(String[] args) {
        List<Sneaker> catalog = List.of(new Sneaker("URBAN-42"), new Sneaker("NIGHT-43"));
        ReservationService service = new ReservationService();
        int requestedSize;
        try {
            requestedSize = service.readSize(args.length == 0 ? "42" : args[0]);
        } catch (IllegalArgumentException failure) {
            System.err.println(failure.getMessage());
            return;
        }
        String status = String.join("", "RE", "SERVED");
        System.out.println("Catalog: " + catalog.size());
        System.out.println("Size: " + requestedSize);
        System.out.println("Reserved: " + service.isReserved(status));
        System.out.println("Unique pairs: " + new HashSet<>(List.of(catalog.get(0), new Sneaker("URBAN-42"))).size());
    }
}
