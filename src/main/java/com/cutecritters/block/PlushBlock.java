package com.cutecritters.block;

import com.cutecritters.Bond;
import com.cutecritters.entity.CritterEntity;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** A small plush toy. Cute, until the player's bond with the valley is high. */
public class PlushBlock extends HorizontalDirectionalBlock {
    private static final VoxelShape SHAPE = Block.box(3.0D, 0.0D, 3.0D, 13.0D, 13.0D, 13.0D);
    private final String kind;

    public PlushBlock(Properties properties, String kind) {
        super(properties);
        this.kind = kind;
        this.registerDefaultState(this.stateDefinition.any().setValue(FACING, net.minecraft.core.Direction.NORTH));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FACING);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext context) {
        return this.defaultBlockState().setValue(FACING, context.getHorizontalDirection().getOpposite());
    }

    @Override
    public VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }

    @Override
    public InteractionResult use(BlockState state, Level level, BlockPos pos, Player player,
                                 InteractionHand hand, BlockHitResult hit) {
        if (!level.isClientSide && hand == InteractionHand.MAIN_HAND) {
            boolean eerie = Bond.get(player) >= CritterEntity.CREEPY_BOND;
            player.displayClientMessage(Component.translatable("plush.cutecritters." + this.kind + (eerie ? ".1" : ".0"))
                    .withStyle(eerie ? ChatFormatting.DARK_PURPLE : ChatFormatting.LIGHT_PURPLE, ChatFormatting.ITALIC), true);
            level.playSound(null, pos, eerie ? SoundEvents.AMETHYST_BLOCK_RESONATE : SoundEvents.WOOL_PLACE,
                    SoundSource.BLOCKS, 0.8F, eerie ? 0.5F : 1.4F);
            if (!eerie && level instanceof ServerLevel serverLevel) {
                serverLevel.sendParticles(ParticleTypes.HEART, pos.getX() + 0.5D, pos.getY() + 1.0D, pos.getZ() + 0.5D,
                        3, 0.2D, 0.2D, 0.2D, 0.0D);
            }
        }
        return InteractionResult.sidedSuccess(level.isClientSide);
    }
}
