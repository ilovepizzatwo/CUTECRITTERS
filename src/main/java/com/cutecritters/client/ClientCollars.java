package com.cutecritters.client;

import com.cutecritters.CuteCritters;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.ClientPlayerNetworkEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

import java.util.HashSet;
import java.util.Set;
import java.util.UUID;

/** Which players wear a collar, as the server told this client. */
@Mod.EventBusSubscriber(modid = CuteCritters.MODID, value = Dist.CLIENT)
public final class ClientCollars {
    private static final Set<UUID> WORN = new HashSet<>();

    private ClientCollars() {
    }

    public static void set(UUID player, boolean worn) {
        if (worn) {
            WORN.add(player);
        } else {
            WORN.remove(player);
        }
    }

    public static boolean has(UUID player) {
        return WORN.contains(player);
    }

    @SubscribeEvent
    public static void onLogout(ClientPlayerNetworkEvent.LoggingOut event) {
        WORN.clear();
    }
}
