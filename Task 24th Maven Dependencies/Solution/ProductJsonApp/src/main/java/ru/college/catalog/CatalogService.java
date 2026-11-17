package ru.college.catalog;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;

import java.util.List;

/**
 * Reads the catalog from JSON, writes it back and answers simple questions about it.
 */
public class CatalogService {

    private final ObjectMapper mapper = new ObjectMapper()
            .enable(SerializationFeature.INDENT_OUTPUT);

    public List<Product> parse(String json) throws JsonProcessingException {
        return mapper.readValue(json, new TypeReference<List<Product>>() { });
    }

    public String toJson(List<Product> products) throws JsonProcessingException {
        return mapper.writeValueAsString(products);
    }

    public List<Product> inStock(List<Product> products) {
        return products.stream().filter(Product::inStock).toList();
    }

    public List<Product> byCategory(List<Product> products, String category) {
        return products.stream().filter(p -> p.category().equals(category)).toList();
    }

    public int totalPrice(List<Product> products) {
        return products.stream().mapToInt(Product::price).sum();
    }
}
