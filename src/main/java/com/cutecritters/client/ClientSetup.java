package com.cutecritters.client;

import com.cutecritters.CuteCritters;
import com.cutecritters.entity.CritterEntity;
import com.cutecritters.entity.FireflyEntity;
import com.cutecritters.entity.FoxCubEntity;
import com.cutecritters.entity.ModEntities;
import com.cutecritters.entity.WeaselEntity;
import net.minecraft.client.model.ChickenModel;
import net.minecraft.client.model.OcelotModel;
import net.minecraft.client.model.geom.ModelLayers;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.player.PlayerRenderer;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.EntityRenderersEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

@Mod.EventBusSubscriber(modid = CuteCritters.MODID, bus = Mod.EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public class ClientSetup {

    /** A renderer for one of the hand-made critters: model layer and textures are found by name. */
    private static <T extends CritterEntity> EntityRendererProvider<T> critter(String name, float shadow, float size, boolean glow) {
        return ctx -> {
            CritterRenderer<T, CritterPartsModel<T>> renderer = new CritterRenderer<T, CritterPartsModel<T>>(ctx,
                    new CritterPartsModel<T>(ctx.bakeLayer(CritterModels.layer(name))), shadow, size, name);
            if (glow) {
                renderer.addLayer(new CritterGlowLayer<T, CritterPartsModel<T>>(renderer, name));
            }
            return renderer;
        };
    }

    @SubscribeEvent
    public static void registerLayerDefinitions(EntityRenderersEvent.RegisterLayerDefinitions event) {
        event.registerLayerDefinition(CritterModels.layer("cloud_sheep"), CritterModels::cloudSheep);
        event.registerLayerDefinition(CritterModels.layer("mini_dragon"), CritterModels::miniDragon);
        event.registerLayerDefinition(CritterModels.layer("gingerbread_bear"), CritterModels::gingerbreadBear);
        event.registerLayerDefinition(CritterModels.layer("marshmallow_bunny"), CritterModels::marshmallowBunny);
        event.registerLayerDefinition(CritterModels.layer("moon_moth"), CritterModels::moonMoth);
        event.registerLayerDefinition(CritterModels.layer("candy_turtle"), CritterModels::candyTurtle);
        event.registerLayerDefinition(CritterModels.layer("plush_kitten"), CritterModels::plushKitten);
        event.registerLayerDefinition(CollarLayer.LAYER, CollarLayer::createLayer);
    }

    @SubscribeEvent
    public static void addLayers(EntityRenderersEvent.AddLayers event) {
        for (String skin : event.getSkins()) {
            PlayerRenderer renderer = event.getSkin(skin);
            if (renderer != null) {
                renderer.addLayer(new CollarLayer(renderer, event.getEntityModels()));
            }
        }
    }

    @SubscribeEvent
    public static void registerRenderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ModEntities.WATCHER.get(), WatcherRenderer::new);
        event.registerEntityRenderer(ModEntities.MIMIC.get(), MimicRenderer::new);
        event.registerEntityRenderer(ModEntities.FOLK.get(), FolkRenderer::new);
        event.registerEntityRenderer(ModEntities.SHADOW.get(), ShadowRenderer::new);

        event.registerEntityRenderer(ModEntities.FOX_CUB.get(), ctx ->
                new CritterRenderer<FoxCubEntity, OcelotModel<FoxCubEntity>>(ctx,
                        new OcelotModel<>(ctx.bakeLayer(ModelLayers.OCELOT)), 0.3F, 0.85F, "fox_cub"));

        event.registerEntityRenderer(ModEntities.WEASEL.get(), ctx ->
                new CritterRenderer<WeaselEntity, OcelotModel<WeaselEntity>>(ctx,
                        new OcelotModel<>(ctx.bakeLayer(ModelLayers.OCELOT)), 0.2F, 0.6F, "weasel"));

        event.registerEntityRenderer(ModEntities.FIREFLY.get(), ctx -> {
            CritterRenderer<FireflyEntity, ChickenModel<FireflyEntity>> renderer =
                    new CritterRenderer<FireflyEntity, ChickenModel<FireflyEntity>>(ctx,
                            new ChickenModel<>(ctx.bakeLayer(ModelLayers.CHICKEN)), 0.1F, 0.45F, "firefly");
            renderer.addLayer(new CritterGlowLayer<FireflyEntity, ChickenModel<FireflyEntity>>(renderer, "firefly"));
            return renderer;
        });

        event.registerEntityRenderer(ModEntities.CLOUD_SHEEP.get(),
                ClientSetup.<com.cutecritters.entity.CloudSheepEntity>critter("cloud_sheep", 0.5F, 1.0F, false));
        event.registerEntityRenderer(ModEntities.MINI_DRAGON.get(),
                ClientSetup.<com.cutecritters.entity.MiniDragonEntity>critter("mini_dragon", 0.3F, 0.95F, false));
        event.registerEntityRenderer(ModEntities.GINGERBREAD_BEAR.get(),
                ClientSetup.<com.cutecritters.entity.GingerbreadBearEntity>critter("gingerbread_bear", 0.45F, 1.0F, false));
        event.registerEntityRenderer(ModEntities.MARSHMALLOW_BUNNY.get(),
                ClientSetup.<com.cutecritters.entity.MarshmallowBunnyEntity>critter("marshmallow_bunny", 0.25F, 0.9F, false));
        event.registerEntityRenderer(ModEntities.MOON_MOTH.get(),
                ClientSetup.<com.cutecritters.entity.MoonMothEntity>critter("moon_moth", 0.15F, 0.75F, true));
        event.registerEntityRenderer(ModEntities.CANDY_TURTLE.get(),
                ClientSetup.<com.cutecritters.entity.CandyTurtleEntity>critter("candy_turtle", 0.35F, 1.0F, false));
        event.registerEntityRenderer(ModEntities.PLUSH_KITTEN.get(),
                ClientSetup.<com.cutecritters.entity.PlushKittenEntity>critter("plush_kitten", 0.25F, 0.95F, false));
    }
}
