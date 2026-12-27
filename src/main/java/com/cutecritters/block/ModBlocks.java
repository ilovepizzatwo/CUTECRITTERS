package com.cutecritters.block;

import com.cutecritters.CuteCritters;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.material.MapColor;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

public class ModBlocks {
    public static final DeferredRegister<Block> BLOCKS =
            DeferredRegister.create(ForgeRegistries.BLOCKS, CuteCritters.MODID);

    private static BlockBehaviour.Properties burnt() {
        return BlockBehaviour.Properties.copy(Blocks.TORCH).lightLevel(state -> 0);
    }

    public static final RegistryObject<Block> BURNT_TORCH = BLOCKS.register("burnt_torch",
            () -> new BurntTorchBlock(burnt()));

    public static final RegistryObject<Block> BURNT_WALL_TORCH = BLOCKS.register("burnt_wall_torch",
            () -> new BurntWallTorchBlock(burnt()));

    /** The core of the altar: right-click to end the story, break it to break the ritual. */
    public static final RegistryObject<Block> ALTAR_CORE = BLOCKS.register("altar_core",
            () -> new AltarCoreBlock(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_LIGHT_GRAY)
                    .strength(8.0F, 3600000.0F).lightLevel(state -> 8)));

    public static final RegistryObject<Block> SUGAR_BLOCK = BLOCKS.register("sugar_block",
            () -> new Block(BlockBehaviour.Properties.of().mapColor(MapColor.SNOW).strength(0.6F).sound(SoundType.SAND)));
    public static final RegistryObject<Block> GINGERBREAD_BLOCK = BLOCKS.register("gingerbread_block",
            () -> new Block(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_BROWN).strength(1.5F, 4.0F).sound(SoundType.WOOD)));
    public static final RegistryObject<Block> FIREFLY_LAMP = BLOCKS.register("firefly_lamp",
            () -> new Block(BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_YELLOW).strength(0.5F)
                    .sound(SoundType.GLASS).lightLevel(state -> 13)));

    private static BlockBehaviour.Properties plush(MapColor color) {
        return BlockBehaviour.Properties.of().mapColor(color).strength(0.3F).sound(SoundType.WOOL).noOcclusion();
    }

    public static final RegistryObject<Block> PLUSH_FOX = BLOCKS.register("plush_fox",
            () -> new PlushBlock(plush(MapColor.COLOR_ORANGE), "plush_fox"));
    public static final RegistryObject<Block> PLUSH_SHEEP = BLOCKS.register("plush_sheep",
            () -> new PlushBlock(plush(MapColor.SNOW), "plush_sheep"));
    public static final RegistryObject<Block> PLUSH_DRAGON = BLOCKS.register("plush_dragon",
            () -> new PlushBlock(plush(MapColor.COLOR_PURPLE), "plush_dragon"));
}
