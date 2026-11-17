package ru.college.catalog;

import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.util.List;

public class Main {

    public static void main(String[] args) throws IOException {
        CatalogService service = new CatalogService();

        String json;
        try (InputStream in = Main.class.getResourceAsStream("/products.json")) {
            json = new String(in.readAllBytes(), StandardCharsets.UTF_8);
        }

        List<Product> all = service.parse(json);
        List<Product> available = service.inStock(all);

        System.out.println("Models: " + all.size());
        System.out.println("In stock: " + available.size());
        System.out.println("Total price of models in stock: " + service.totalPrice(available));
        System.out.println("Running models: " + service.byCategory(all, "Running").size());
        System.out.println();
        System.out.println(service.toJson(available));
    }
}
