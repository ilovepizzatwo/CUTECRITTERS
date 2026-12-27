package com.cutecritters.item;

import com.cutecritters.CuteCritters;
import com.cutecritters.block.ModBlocks;
import com.cutecritters.entity.ModEntities;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.level.block.Block;
import net.minecraftforge.common.ForgeSpawnEggItem;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.CreativeModeTabs;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.Rarity;
import net.minecraftforge.event.BuildCreativeModeTabContentsEvent;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

public class ModItems {
    public static final DeferredRegister<Item> ITEMS =
            DeferredRegister.create(ForgeRegistries.ITEMS, CuteCritters.MODID);

    public static final RegistryObject<Item> CRITTER_COOKIE = ITEMS.register("critter_cookie",
            () -> new CritterCookieItem(new Item.Properties().food(
                    new FoodProperties.Builder().nutrition(2).saturationMod(0.4F).alwaysEat().fast().build())));

    public static final RegistryObject<Item> LORE_NOTE = ITEMS.register("lore_note",
            () -> new LoreNoteItem(new Item.Properties().stacksTo(1).rarity(Rarity.UNCOMMON)));

    public static final RegistryObject<Item> VALLEY_KEY = ITEMS.register("valley_key",
            () -> new ValleyKeyItem(new Item.Properties().stacksTo(1).rarity(Rarity.RARE)));

    public static final RegistryObject<Item> SPECIAL_COOKIE = ITEMS.register("special_cookie",
            () -> new SpecialCookieItem(new Item.Properties().stacksTo(1).rarity(Rarity.EPIC).food(
                    new FoodProperties.Builder().nutrition(4).saturationMod(0.6F).alwaysEat().build())));

    public static final RegistryObject<Item> ALTAR_CORE = ITEMS.register("altar_core",
            () -> new BlockItem(ModBlocks.ALTAR_CORE.get(), new Item.Properties().rarity(Rarity.EPIC)));

    public static final RegistryObject<Item> CRITTER_COLLAR = ITEMS.register("critter_collar",
            () -> new CritterCollarItem(new Item.Properties().stacksTo(16)));

    public static final RegistryObject<Item> SUGAR_BLOCK = blockItem("sugar_block", ModBlocks.SUGAR_BLOCK);
    public static final RegistryObject<Item> GINGERBREAD_BLOCK = blockItem("gingerbread_block", ModBlocks.GINGERBREAD_BLOCK);
    public static final RegistryObject<Item> FIREFLY_LAMP = blockItem("firefly_lamp", ModBlocks.FIREFLY_LAMP);
    public static final RegistryObject<Item> PLUSH_FOX = blockItem("plush_fox", ModBlocks.PLUSH_FOX);
    public static final RegistryObject<Item> PLUSH_SHEEP = blockItem("plush_sheep", ModBlocks.PLUSH_SHEEP);
    public static final RegistryObject<Item> PLUSH_DRAGON = blockItem("plush_dragon", ModBlocks.PLUSH_DRAGON);

    private static RegistryObject<Item> blockItem(String name, RegistryObject<Block> block) {
        return ITEMS.register(name, () -> new BlockItem(block.get(), new Item.Properties()));
    }

    public static final RegistryObject<Item> FOX_CUB_EGG = ITEMS.register("fox_cub_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.FOX_CUB, 0xE8873C, 0xFFF1D6, new Item.Properties()));
    public static final RegistryObject<Item> CLOUD_SHEEP_EGG = ITEMS.register("cloud_sheep_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.CLOUD_SHEEP, 0xF2F6FF, 0xA8D4FF, new Item.Properties()));
    public static final RegistryObject<Item> MINI_DRAGON_EGG = ITEMS.register("mini_dragon_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.MINI_DRAGON, 0xA046C8, 0xFFB23C, new Item.Properties()));
    public static final RegistryObject<Item> FIREFLY_EGG = ITEMS.register("firefly_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.FIREFLY, 0xFFF078, 0x3C3C28, new Item.Properties()));
    public static final RegistryObject<Item> WEASEL_EGG = ITEMS.register("weasel_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.WEASEL, 0x96704F, 0xF0E0C8, new Item.Properties()));

    public static final RegistryObject<Item> GINGERBREAD_BEAR_EGG = ITEMS.register("gingerbread_bear_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.GINGERBREAD_BEAR, 0xAC6A38, 0xFAF6EC, new Item.Properties()));
    public static final RegistryObject<Item> MARSHMALLOW_BUNNY_EGG = ITEMS.register("marshmallow_bunny_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.MARSHMALLOW_BUNNY, 0xFFEEF4, 0xFFB2CD, new Item.Properties()));
    public static final RegistryObject<Item> MOON_MOTH_EGG = ITEMS.register("moon_moth_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.MOON_MOTH, 0xEEE8D6, 0x9696E1, new Item.Properties()));
    public static final RegistryObject<Item> CANDY_TURTLE_EGG = ITEMS.register("candy_turtle_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.CANDY_TURTLE, 0x8CD7AA, 0xE24A5C, new Item.Properties()));
    public static final RegistryObject<Item> PLUSH_KITTEN_EGG = ITEMS.register("plush_kitten_spawn_egg",
            () -> new ForgeSpawnEggItem(ModEntities.PLUSH_KITTEN, 0xBAB0CD, 0xF0AAC8, new Item.Properties()));

    public static void onCreativeTab(BuildCreativeModeTabContentsEvent event) {
        if (event.getTabKey() == CreativeModeTabs.SPAWN_EGGS) {
            event.accept(FOX_CUB_EGG);
            event.accept(CLOUD_SHEEP_EGG);
            event.accept(MINI_DRAGON_EGG);
            event.accept(FIREFLY_EGG);
            event.accept(WEASEL_EGG);
            event.accept(GINGERBREAD_BEAR_EGG);
            event.accept(MARSHMALLOW_BUNNY_EGG);
            event.accept(MOON_MOTH_EGG);
            event.accept(CANDY_TURTLE_EGG);
            event.accept(PLUSH_KITTEN_EGG);
        }
        if (event.getTabKey() == CreativeModeTabs.BUILDING_BLOCKS) {
            event.accept(SUGAR_BLOCK);
            event.accept(GINGERBREAD_BLOCK);
        }
        if (event.getTabKey() == CreativeModeTabs.FUNCTIONAL_BLOCKS) {
            event.accept(FIREFLY_LAMP);
            event.accept(PLUSH_FOX);
            event.accept(PLUSH_SHEEP);
            event.accept(PLUSH_DRAGON);
        }
        if (event.getTabKey() == CreativeModeTabs.FOOD_AND_DRINKS) {
            event.accept(CRITTER_COOKIE);
        }
        if (event.getTabKey() == CreativeModeTabs.TOOLS_AND_UTILITIES) {
            for (int i = 0; i < LoreNoteItem.NORMAL_COUNT; i++) {
                event.accept(LoreNoteItem.create(i));
            }
            for (int i = 0; i < ValleyKeyItem.KINDS; i++) {
                event.accept(ValleyKeyItem.create(i));
            }
            event.accept(SPECIAL_COOKIE);
            event.accept(CRITTER_COLLAR);
            event.accept(ALTAR_CORE);
        }
    }
}
