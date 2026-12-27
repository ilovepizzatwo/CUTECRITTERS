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

/** Gingerbread bear. Hugs its owner: a little damage resistance now and then. Brings sweets. */
public class GingerbreadBearEntity extends CritterEntity {
    public GingerbreadBearEntity(EntityType<? extends CritterEntity> type, Level level) {
        super(type, level);
    }

    @Override
    protected void ability(ServerPlayer owner, int bond) {
        if (this.distanceToSqr(owner) < 64.0D && this.tickCount % 300 == 0) {
            owner.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 160, 0, true, false, true));
        }
    }

    @Override
    protected ItemStack makeGift(ServerPlayer owner, int bond) {
        int roll = this.random.nextInt(10);
        if (roll < 5) {
            return new ItemStack(ModItems.CRITTER_COOKIE.get(), 1 + this.random.nextInt(2));
        }
        if (roll < 9) {
            return new ItemStack(Items.SUGAR, 2 + this.random.nextInt(3));
        }
        return new ItemStack(ModItems.GINGERBREAD_BLOCK.get());
    }
}
