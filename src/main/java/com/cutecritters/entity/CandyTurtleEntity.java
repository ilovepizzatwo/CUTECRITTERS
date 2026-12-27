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

/** Candy turtle. Lets its owner breathe under water while it is near. Brings sugar and the odd scute. */
public class CandyTurtleEntity extends CritterEntity {
    public CandyTurtleEntity(EntityType<? extends CritterEntity> type, Level level) {
        super(type, level);
    }

    @Override
    protected void ability(ServerPlayer owner, int bond) {
        if (owner.isEyeInFluid(FluidTags.WATER)) {
            owner.addEffect(new MobEffectInstance(MobEffects.WATER_BREATHING, 100, 0, true, false, true));
        }
    }

    @Override
    protected ItemStack makeGift(ServerPlayer owner, int bond) {
        if (this.random.nextInt(8) == 0) {
            return new ItemStack(Items.SCUTE);
        }
        return new ItemStack(Items.SUGAR, 1 + this.random.nextInt(3));
    }
}
