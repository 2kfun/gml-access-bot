package org.pluk.accessor.impl;

import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.UUID;

public class HttpUserRepository {
    private final String apiUrl;
    private final String secretKey;
    private final HttpClient client;

    public HttpUserRepository(String apiUrl, String secretKey) {
        this.apiUrl = apiUrl;
        this.secretKey = secretKey;
        this.client = HttpClient.newHttpClient();
    }

    public JsonObject fetchUserData(UUID uuid) {
        try {
            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(apiUrl + "?uuid=" + uuid.toString()))
                    .header("Authorization", secretKey)
                    .GET()
                    .build();

            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());

            if (response.statusCode() != 200) {
                System.err.println("API Error: " + response.statusCode());
                return null;
            }

            return JsonParser.parseString(response.body()).getAsJsonObject();
        } catch (Exception e) {
            e.printStackTrace();
            return null;
        }
    }
}