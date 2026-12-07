package sneakers;

import java.util.*;

public class ReservationApp {
    public static void main(String[] args) {
        List<Sneaker> catalog = List.of(new Sneaker("URBAN-42"), new Sneaker("NIGHT-43"));
        ReservationService service = new ReservationService();
        int RequestedSize = service.readSize(args.length == 0 ? "42" : args[0]);
        String status = String.join("", "RE", "SERVED");
        System.out.println("Catalog: " + catalog.size());
        System.out.println("Size: " + RequestedSize);
        System.out.println("Reserved: " + service.isReserved(status));
        System.out.println("Unique pairs: " + new HashSet<>(List.of(catalog.get(0), new Sneaker("URBAN-42"))).size());
    }
}
