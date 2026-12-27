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

/** Marshmallow bunny. Makes its owner bounce higher when it is close. Brings carrots. */
public class MarshmallowBunnyEntity extends CritterEntity {
    public MarshmallowBunnyEntity(EntityType<? extends CritterEntity> type, Level level) {
        super(type, level);
    }

    @Override
    protected void ability(ServerPlayer owner, int bond) {
        if (this.distanceToSqr(owner) < 100.0D) {
            owner.addEffect(new MobEffectInstance(MobEffects.JUMP, 60, 1, true, false, true));
        }
    }

    @Override
    protected ItemStack makeGift(ServerPlayer owner, int bond) {
        if (this.random.nextInt(8) == 0) {
            return new ItemStack(Items.GOLDEN_CARROT);
        }
        return new ItemStack(Items.CARROT, 1 + this.random.nextInt(3));
    }
}
