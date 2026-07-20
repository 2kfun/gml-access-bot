package org.pluk.accessor;

import net.minecraftforge.common.ForgeConfigSpec;

public class Config {
    public static final ForgeConfigSpec.Builder BUILDER = new ForgeConfigSpec.Builder();
    public static final ForgeConfigSpec SPEC;

    public static final ForgeConfigSpec.ConfigValue<String> API_URL;
    public static final ForgeConfigSpec.ConfigValue<String> SECRET_KEY;

    static {
        BUILDER.push("api");

        API_URL = BUILDER.define("apiUrl", "https://example.com/api/v1/");

        SECRET_KEY = BUILDER.define("secretKey", "secret_key");

        BUILDER.pop();

        SPEC = BUILDER.build();
    }
}