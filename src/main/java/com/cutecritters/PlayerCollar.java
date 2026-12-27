package com.cutecritters;

import com.cutecritters.entity.CritterEntity;
import com.cutecritters.item.ModItems;
import com.cutecritters.net.CollarPacket;
import com.cutecritters.net.ModNetwork;
import com.mojang.brigadier.Command;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.Commands;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.event.RegisterCommandsEvent;
import net.minecraftforge.event.entity.player.PlayerEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

/**
 * A collar worn by a player. While it is on, the valley keeps its fear events quiet (never past stage 1),
 * until the bond is as high as {@link CritterEntity#COLLAR_LIMIT}. The wearer can always take it off
 * with /collar off, and nobody can put one on a player without that player seeing it.
 */
@Mod.EventBusSubscriber(modid = CuteCritters.MODID)
public final class PlayerCollar {
    private static final String KEY = "cutecrittersCollar";

    private PlayerCollar() {
    }

    private static CompoundTag tag(Player player) {
        CompoundTag root = player.getPersistentData();
        if (!root.contains(Player.PERSISTED_NBT_TAG, 10)) {
            root.put(Player.PERSISTED_NBT_TAG, new CompoundTag());
        }
        return root.getCompound(Player.PERSISTED_NBT_TAG);
    }

    public static boolean isWorn(Player player) {
        return tag(player).getBoolean(KEY);
    }

    /** True while the collar is actually holding the fear back. */
    public static boolean holds(Player player) {
        return isWorn(player) && Bond.get(player) < CritterEntity.COLLAR_LIMIT;
    }

    private static void say(ServerPlayer player, String key, Object arg, ChatFormatting... styles) {
        player.sendSystemMessage(Component.translatable(key, arg).withStyle(styles));
    }

    private static void hearts(ServerPlayer player) {
        if (player.level() instanceof ServerLevel level) {
            level.sendParticles(ParticleTypes.HEART, player.getX(), player.getY() + 1.9D, player.getZ(),
                    5, 0.3D, 0.2D, 0.3D, 0.0D);
        }
    }

    /**
     * Uses a collar item on a player (or on yourself when sneaking). Puts the collar on, or takes it off
     * when it is already worn. Returns true when the item was used up.
     */
    public static boolean toggle(ServerPlayer actor, ServerPlayer wearer, ItemStack stack) {
        boolean self = actor == wearer;
        CompoundTag tag = tag(wearer);
        if (tag.getBoolean(KEY)) {
            tag.putBoolean(KEY, false);
            broadcast(wearer);
            giveBack(actor);
            if (self) {
                say(actor, "collar.cutecritters.player.off.self", actor.getDisplayName(), ChatFormatting.GRAY, ChatFormatting.ITALIC);
            } else {
                say(actor, "collar.cutecritters.player.off.actor", wearer.getDisplayName(), ChatFormatting.GRAY, ChatFormatting.ITALIC);
                say(wearer, "collar.cutecritters.player.off.target", actor.getDisplayName(), ChatFormatting.GRAY, ChatFormatting.ITALIC);
            }
            return false;
        }
        tag.putBoolean(KEY, true);
        broadcast(wearer);
        hearts(wearer);
        if (self) {
            say(actor, "collar.cutecritters.player.on.self", actor.getDisplayName(), ChatFormatting.LIGHT_PURPLE, ChatFormatting.ITALIC);
        } else {
            say(actor, "collar.cutecritters.player.on.actor", wearer.getDisplayName(), ChatFormatting.LIGHT_PURPLE, ChatFormatting.ITALIC);
            say(wearer, "collar.cutecritters.player.on.target", actor.getDisplayName(), ChatFormatting.LIGHT_PURPLE, ChatFormatting.ITALIC);
        }
        return !actor.getAbilities().instabuild;
    }

    private static void broadcast(ServerPlayer player) {
        ModNetwork.sendToAll(new CollarPacket(player.getUUID(), isWorn(player)));
    }

    private static void giveBack(ServerPlayer player) {
        ItemStack collar = new ItemStack(ModItems.CRITTER_COLLAR.get());
        if (!player.getInventory().add(collar)) {
            player.drop(collar, false);
        }
    }

    /** A player who joins learns who wears a collar, and everyone learns about the newcomer's collar. */
    @SubscribeEvent
    public static void onLogin(PlayerEvent.PlayerLoggedInEvent event) {
        if (!(event.getEntity() instanceof ServerPlayer joined) || joined.getServer() == null) {
            return;
        }
        for (ServerPlayer other : joined.getServer().getPlayerList().getPlayers()) {
            if (isWorn(other)) {
                ModNetwork.sendTo(joined, new CollarPacket(other.getUUID(), true));
            }
        }
        if (isWorn(joined)) {
            broadcast(joined);
        }
    }

    @SubscribeEvent
    public static void onRegisterCommands(RegisterCommandsEvent event) {
        event.getDispatcher().register(Commands.literal("collar")
                .then(Commands.literal("off").executes(ctx -> {
                    ServerPlayer player = ctx.getSource().getPlayerOrException();
                    CompoundTag tag = tag(player);
                    if (!tag.getBoolean(KEY)) {
                        player.sendSystemMessage(Component.translatable("collar.cutecritters.player.none")
                                .withStyle(ChatFormatting.GRAY, ChatFormatting.ITALIC));
                        return Command.SINGLE_SUCCESS;
                    }
                    tag.putBoolean(KEY, false);
                    broadcast(player);
                    giveBack(player);
                    say(player, "collar.cutecritters.player.off.self", player.getDisplayName(),
                            ChatFormatting.GRAY, ChatFormatting.ITALIC);
                    return Command.SINGLE_SUCCESS;
                })));
    }
}
