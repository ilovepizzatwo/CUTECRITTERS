package com.cutecritters.entity;

import com.cutecritters.item.ModItems;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.FluidTags;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;

/** Plush kitten. Purrs the dark away: it clears the Darkness left after the cookie wears off. */
public class PlushKittenEntity extends CritterEntity {
    public PlushKittenEntity(EntityType<? extends CritterEntity> type, Level level) {
        super(type, level);
    }

    @Override
    protected void ability(ServerPlayer owner, int bond) {
        if (this.distanceToSqr(owner) < 64.0D && owner.hasEffect(MobEffects.DARKNESS)) {
            owner.removeEffect(MobEffects.DARKNESS);
        }
    }

    @Override
    protected ItemStack makeGift(ServerPlayer owner, int bond) {
        int roll = this.random.nextInt(8);
        if (roll == 0) {
            return new ItemStack(ModItems.CRITTER_COOKIE.get());
        }
        if (roll < 4) {
            return new ItemStack(Items.STRING, 1 + this.random.nextInt(2));
        }
        return new ItemStack(Items.WHITE_WOOL, 1 + this.random.nextInt(2));
    }
}
