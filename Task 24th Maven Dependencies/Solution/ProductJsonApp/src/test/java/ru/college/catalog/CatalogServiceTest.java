package ru.college.catalog;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;

class CatalogServiceTest {

    private final CatalogService service = new CatalogService();
    private List<Product> products;

    @BeforeEach
    void loadCatalog() throws IOException {
        try (InputStream in = getClass().getResourceAsStream("/products.json")) {
            products = service.parse(new String(in.readAllBytes(), StandardCharsets.UTF_8));
        }
    }

    @Test
    void parsesAllModelsFromJson() {
        assertEquals(6, products.size());
        assertEquals("Urban Classic", products.get(0).title());
    }

    @Test
    void inStockSkipsUnavailableModels() {
        List<Product> available = service.inStock(products);
        assertEquals(5, available.size());
        assertFalse(available.stream().anyMatch(p -> p.title().equals("Desert Walk")));
    }

    @Test
    void filtersByCategory() {
        assertEquals(2, service.byCategory(products, "Running").size());
    }

    @Test
    void sumsPricesOfGivenModels() {
        assertEquals(6490 + 8900, service.totalPrice(products.subList(0, 2)));
    }

    @Test
    void jsonSurvivesRoundTrip() throws IOException {
        assertEquals(products, service.parse(service.toJson(products)));
    }

    @Test
    void brokenJsonIsRejected() {
        assertThrows(IOException.class, () -> service.parse("[{ not json"));
    }
}
