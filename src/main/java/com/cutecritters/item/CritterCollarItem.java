package com.cutecritters.item;

import com.cutecritters.PlayerCollar;
import com.cutecritters.entity.CritterEntity;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.InteractionHand;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/** Right-click your own tamed critter with it. A collared critter stays sweet until the bond is very high. */
public class CritterCollarItem extends Item {
    public CritterCollarItem(Properties properties) {
        super(properties);
    }

    @Override
    public InteractionResult interactLivingEntity(ItemStack stack, Player player, LivingEntity target, InteractionHand hand) {
        if (target instanceof Player) {
            if (player.level().isClientSide) {
                return InteractionResult.SUCCESS;
            }
            if (player instanceof ServerPlayer actor && target instanceof ServerPlayer wearer
                    && PlayerCollar.toggle(actor, wearer, stack)) {
                stack.shrink(1);
            }
            return InteractionResult.CONSUME;
        }
        if (!(target instanceof CritterEntity critter)) {
            return InteractionResult.PASS;
        }
        if (player.level().isClientSide) {
            return InteractionResult.SUCCESS;
        }
        if (!critter.isTame() || !critter.isOwnedBy(player)) {
            player.displayClientMessage(Component.translatable("collar.cutecritters.notYours")
                    .withStyle(ChatFormatting.GRAY, ChatFormatting.ITALIC), true);
            return InteractionResult.CONSUME;
        }
        if (critter.isCollared()) {
            player.displayClientMessage(Component.translatable("collar.cutecritters.already")
                    .withStyle(ChatFormatting.GRAY, ChatFormatting.ITALIC), true);
            return InteractionResult.CONSUME;
        }
        critter.setCollared(true);
        if (!player.getAbilities().instabuild) {
            stack.shrink(1);
        }
        critter.level().broadcastEntityEvent(critter, (byte) 7);
        player.displayClientMessage(Component.translatable("collar.cutecritters.put")
                .withStyle(ChatFormatting.LIGHT_PURPLE, ChatFormatting.ITALIC), true);
        return InteractionResult.CONSUME;
    }

    /** Sneak + right-click in the air: put the collar on yourself (or take yours off). */
    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);
        if (!player.isShiftKeyDown()) {
            return InteractionResultHolder.pass(stack);
        }
        if (!level.isClientSide && player instanceof ServerPlayer self && PlayerCollar.toggle(self, self, stack)) {
            stack.shrink(1);
        }
        return InteractionResultHolder.sidedSuccess(stack, level.isClientSide);
    }

    @Override
    public void appendHoverText(ItemStack stack, Level level, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("item.cutecritters.critter_collar.tip")
                .withStyle(ChatFormatting.GRAY, ChatFormatting.ITALIC));
    }
}
