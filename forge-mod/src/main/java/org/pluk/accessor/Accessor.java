package org.pluk.accessor;

import com.google.gson.JsonObject;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraftforge.event.entity.player.PlayerEvent;
import net.minecraftforge.event.entity.player.PlayerNegotiationEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import org.pluk.accessor.impl.HttpUserRepository;
import com.mojang.logging.LogUtils;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.config.ModConfig;
import net.minecraftforge.fml.event.lifecycle.FMLCommonSetupEvent;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;
import org.slf4j.Logger;

import java.time.Instant;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

@Mod(Accessor.MODID)
public class Accessor {
    public static final String MODID = "accessor";
    private static final Logger LOGGER = LogUtils.getLogger();
    public static final Map<UUID, String> pendingKicks = new ConcurrentHashMap<>();
    private HttpUserRepository userRepository;

    public Accessor() {
        IEventBus modEventBus = FMLJavaModLoadingContext.get().getModEventBus();
        modEventBus.addListener(this::commonSetup);
        MinecraftForge.EVENT_BUS.register(this);
        FMLJavaModLoadingContext.get().registerConfig(ModConfig.Type.COMMON, Config.SPEC);
    }

    private HttpUserRepository getUserRepository() {
        if (userRepository == null) {
            userRepository = new HttpUserRepository(Config.API_URL.get(), Config.SECRET_KEY.get());
        }
        return userRepository;
    }

    private void commonSetup(final FMLCommonSetupEvent event) {
        LOGGER.info("Accessor standing up");
    }

    @SubscribeEvent
    public void onPlayerJoin(PlayerEvent.PlayerLoggedInEvent playerLoggedInEvent) {
        if (!(playerLoggedInEvent.getEntity() instanceof ServerPlayer player)) return;

        if (pendingKicks.containsKey(player.getUUID())) {
            Component reason = Component.literal(pendingKicks.remove(player.getUUID()));
            player.getServer().execute(() -> player.connection.disconnect(reason));
        }
    }

    @SubscribeEvent
    public void onPlayerLogin(PlayerNegotiationEvent negotiationEvent) {
        if (negotiationEvent.getProfile() == null || negotiationEvent.getProfile().getId() == null) {
            negotiationEvent.getConnection().disconnect(Component.literal("§cОшибка: Не удалось определить UUID."));
            return;
        }

        UUID uuid = negotiationEvent.getProfile().getId();
        negotiationEvent.enqueueWork(() -> {
            JsonObject json = getUserRepository().fetchUserData(uuid);
            if (json == null) {
                pendingKicks.put(uuid, "Не удалось проверить аккаунт");
            }
            else if (!Instant.ofEpochSecond(json.get("expiry_timestamp").getAsLong()).isAfter(Instant.now())) {
                pendingKicks.put(uuid, "§cВаша проходка истекла. Вы можете купить или продлить проходку в боте");
            }
            else if (json.get("is_banned").getAsBoolean()) {
                pendingKicks.put(uuid, "§cВы забанены");
            }
        });
    }
}
