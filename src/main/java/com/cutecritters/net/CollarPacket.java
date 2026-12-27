package com.cutecritters.net;

import com.cutecritters.client.ClientCollars;
import net.minecraft.network.FriendlyByteBuf;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.fml.DistExecutor;
import net.minecraftforge.network.NetworkEvent;

import java.util.UUID;
import java.util.function.Supplier;

/** Server to every client: this player wears (or no longer wears) a collar, so the client can draw it. */
public class CollarPacket {
    private final UUID player;
    private final boolean worn;

    public CollarPacket(UUID player, boolean worn) {
        this.player = player;
        this.worn = worn;
    }

    public static void encode(CollarPacket packet, FriendlyByteBuf buf) {
        buf.writeUUID(packet.player);
        buf.writeBoolean(packet.worn);
    }

    public static CollarPacket decode(FriendlyByteBuf buf) {
        return new CollarPacket(buf.readUUID(), buf.readBoolean());
    }

    public static void handle(CollarPacket packet, Supplier<NetworkEvent.Context> ctx) {
        ctx.get().enqueueWork(() -> DistExecutor.unsafeRunWhenOn(Dist.CLIENT,
                () -> () -> ClientCollars.set(packet.player, packet.worn)));
        ctx.get().setPacketHandled(true);
    }
}
