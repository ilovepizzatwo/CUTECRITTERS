package com.cutecritters.client;

import com.cutecritters.CuteCritters;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.resources.ResourceLocation;

/**
 * The hand-made critter models. Every box here has a twin in tools/make_critter_textures.py
 * (same texOffs and size), so change them together.
 */
public final class CritterModels {
    private CritterModels() {
    }

    public static ModelLayerLocation layer(String name) {
        return new ModelLayerLocation(new ResourceLocation(CuteCritters.MODID, name), "main");
    }

    private static PartDefinition add(PartDefinition parent, String name, int u, int v,
                                      float x, float y, float z, float w, float h, float d, PartPose pose) {
        return parent.addOrReplaceChild(name, CubeListBuilder.create().texOffs(u, v).addBox(x, y, z, w, h, d), pose);
    }

    private static PartPose at(float x, float y, float z) {
        return PartPose.offset(x, y, z);
    }

    // ------------------------------------------------------------------ fox cub (64x32)

    public static LayerDefinition foxCub() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -2.5F, -2.5F, -4, 5, 5, 8, at(0, 17.5F, 0));
        PartDefinition head = add(root, "head", 26, 0, -3, -3, -4, 6, 5, 5, at(0, 16.5F, -4));
        add(head, "snout", 48, 0, -1.5F, 0, -3, 3, 2, 3, at(0, 0, -4));
        add(head, "ear_l", 0, 14, -1, -3, -0.5F, 2, 3, 1, PartPose.offsetAndRotation(2, -3, -1.5F, 0, 0, 0.15F));
        add(head, "ear_r", 0, 14, -1, -3, -0.5F, 2, 3, 1, PartPose.offsetAndRotation(-2, -3, -1.5F, 0, 0, -0.15F));
        add(root, "leg_fl", 8, 14, -1, 0, -1, 2, 4, 2, at(1.8F, 20, -2.8F));
        add(root, "leg_fr", 8, 14, -1, 0, -1, 2, 4, 2, at(-1.8F, 20, -2.8F));
        add(root, "leg_bl", 8, 14, -1, 0, -1, 2, 4, 2, at(1.8F, 20, 2.8F));
        add(root, "leg_br", 8, 14, -1, 0, -1, 2, 4, 2, at(-1.8F, 20, 2.8F));
        PartDefinition tail = add(root, "tail", 18, 14, -2, -2, 0, 4, 4, 5, PartPose.offsetAndRotation(0, 17, 3.5F, 0.45F, 0, 0));
        add(tail, "tail_tip", 36, 14, -2, -2, 0, 4, 4, 2, at(0, 0, 5));
        return LayerDefinition.create(mesh, 64, 32);
    }

    // ------------------------------------------------------------------ weasel (64x32)

    public static LayerDefinition weasel() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -2, -2, -5.5F, 4, 4, 11, at(0, 19.5F, 0));
        PartDefinition head = add(root, "head", 30, 0, -2, -2, -4, 4, 4, 4, at(0, 18.5F, -5.5F));
        add(head, "snout", 46, 0, -1, 0, -2, 2, 2, 2, at(0, 0, -4));
        add(head, "ear_l", 54, 0, -1, -2, -0.5F, 2, 2, 1, PartPose.offsetAndRotation(1.6F, -2, -1.5F, 0, 0, 0.1F));
        add(head, "ear_r", 54, 0, -1, -2, -0.5F, 2, 2, 1, PartPose.offsetAndRotation(-1.6F, -2, -1.5F, 0, 0, -0.1F));
        add(root, "leg_fl", 0, 16, -1, 0, -1, 2, 3, 2, at(1.5F, 21, -4));
        add(root, "leg_fr", 0, 16, -1, 0, -1, 2, 3, 2, at(-1.5F, 21, -4));
        add(root, "leg_bl", 0, 16, -1, 0, -1, 2, 3, 2, at(1.5F, 21, 4));
        add(root, "leg_br", 0, 16, -1, 0, -1, 2, 3, 2, at(-1.5F, 21, 4));
        PartDefinition tail = add(root, "tail", 10, 16, -1, -1, 0, 2, 2, 6, PartPose.offsetAndRotation(0, 19, 5.5F, 0.3F, 0, 0));
        add(tail, "tail_tip", 26, 16, -1, -1, 0, 2, 2, 2, at(0, 0, 6));
        return LayerDefinition.create(mesh, 64, 32);
    }

    // ------------------------------------------------------------------ firefly (64x32)

    public static LayerDefinition firefly() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -2, -1.5F, -2, 4, 3, 4, at(0, 19, -1));
        add(root, "abdomen", 16, 0, -2.5F, -2, 0, 5, 4, 6, at(0, 19.5F, 1));
        PartDefinition head = add(root, "head", 38, 0, -1.5F, -1.5F, -3, 3, 3, 3, at(0, 19, -3));
        add(head, "ear_l", 50, 0, -0.5F, -3, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(0.8F, -1, -2.5F, 0.5F, 0, 0.35F));
        add(head, "ear_r", 50, 0, -0.5F, -3, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(-0.8F, -1, -2.5F, 0.5F, 0, -0.35F));
        PartDefinition wl = add(root, "wing_l", 0, 10, 0, -0.5F, 0, 3, 1, 7, PartPose.offsetAndRotation(0.4F, 17.4F, -1.5F, 0, 0, -0.12F));
        add(wl, "membrane", 24, 14, 0, -0.5F, 0, 4, 1, 7, at(3, 0.2F, 0));
        PartDefinition wr = add(root, "wing_r", 0, 10, -3, -0.5F, 0, 3, 1, 7, PartPose.offsetAndRotation(-0.4F, 17.4F, -1.5F, 0, 0, 0.12F));
        add(wr, "membrane", 24, 14, -4, -0.5F, 0, 4, 1, 7, at(-3, 0.2F, 0));
        add(root, "leg_fl", 20, 10, -0.5F, 0, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(1.5F, 20.5F, -2, 0, 0, -0.25F));
        add(root, "leg_fr", 20, 10, -0.5F, 0, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(-1.5F, 20.5F, -2, 0, 0, 0.25F));
        add(root, "leg_bl", 20, 10, -0.5F, 0, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(1.5F, 20.5F, 0, 0, 0, -0.25F));
        add(root, "leg_br", 20, 10, -0.5F, 0, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(-1.5F, 20.5F, 0, 0, 0, 0.25F));
        return LayerDefinition.create(mesh, 64, 32);
    }

    // ------------------------------------------------------------------ cloud sheep (128x64)

    public static LayerDefinition cloudSheep() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -5, -4, -6, 10, 8, 12, at(0, 14, 0));
        add(root, "fluff_top", 0, 22, -4, -3, -4, 8, 3, 8, at(0, 10.5F, 0));
        add(root, "fluff_rear", 34, 22, -3, -2, 0, 6, 4, 6, at(0, 13, 3));
        PartDefinition head = add(root, "head", 46, 0, -3, -4, -6, 6, 6, 6, at(0, 12, -6));
        add(head, "tuft", 72, 0, -2, -6, -4, 4, 2, 4, PartPose.ZERO);
        add(head, "ear_l", 90, 0, 0, 0, -1, 1, 3, 2, PartPose.offsetAndRotation(3, -3, -3, 0, 0, -0.35F));
        add(head, "ear_r", 90, 0, -1, 0, -1, 1, 3, 2, PartPose.offsetAndRotation(-3, -3, -3, 0, 0, 0.35F));
        add(head, "horn_l", 98, 0, 0, -2, -1, 2, 2, 2, at(3, -4, -4));
        add(head, "horn_r", 98, 0, -2, -2, -1, 2, 2, 2, at(-3, -4, -4));
        add(head, "snout", 0, 34, -2, -1, -8, 4, 3, 2, PartPose.ZERO);
        add(root, "leg_fl", 14, 34, -1.5F, 0, -1.5F, 3, 6, 3, at(3, 18, -4));
        add(root, "leg_fr", 14, 34, -1.5F, 0, -1.5F, 3, 6, 3, at(-3, 18, -4));
        add(root, "leg_bl", 14, 34, -1.5F, 0, -1.5F, 3, 6, 3, at(3, 18, 4));
        add(root, "leg_br", 14, 34, -1.5F, 0, -1.5F, 3, 6, 3, at(-3, 18, 4));
        add(root, "tail", 28, 34, -1.5F, -1.5F, 0, 3, 3, 3, at(0, 14, 8.5F));
        return LayerDefinition.create(mesh, 128, 64);
    }

    // ------------------------------------------------------------------ mini dragon (64x64)

    public static LayerDefinition miniDragon() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        PartDefinition body = add(root, "body", 0, 0, -3, -3, -5, 6, 5, 9, at(0, 18, 0));
        add(body, "spike_1", 20, 16, -0.5F, -5, -3, 1, 2, 1, PartPose.ZERO);
        add(body, "spike_2", 20, 16, -0.5F, -5, 0, 1, 2, 1, PartPose.ZERO);
        add(body, "spike_3", 20, 16, -0.5F, -5, 3, 1, 2, 1, PartPose.ZERO);
        PartDefinition head = add(root, "head", 32, 0, -2.5F, -4, -5, 5, 5, 5, at(0, 16, -5));
        add(head, "snout", 0, 16, -1.5F, -1, -8, 3, 2, 3, PartPose.ZERO);
        add(head, "horn_l", 14, 16, -0.5F, -2, -0.5F, 1, 2, 1, PartPose.offsetAndRotation(1.5F, -4, -1, -0.5F, 0, 0));
        add(head, "horn_r", 14, 16, -0.5F, -2, -0.5F, 1, 2, 1, PartPose.offsetAndRotation(-1.5F, -4, -1, -0.5F, 0, 0));
        add(root, "leg_fl", 26, 16, -1, 0, -1, 2, 4, 2, at(2.2F, 20, -3));
        add(root, "leg_fr", 26, 16, -1, 0, -1, 2, 4, 2, at(-2.2F, 20, -3));
        add(root, "leg_bl", 26, 16, -1, 0, -1, 2, 4, 2, at(2.2F, 20, 2.5F));
        add(root, "leg_br", 26, 16, -1, 0, -1, 2, 4, 2, at(-2.2F, 20, 2.5F));
        PartDefinition tail = add(root, "tail", 36, 16, -1.5F, -1.5F, 0, 3, 3, 5, at(0, 18, 4));
        PartDefinition tail2 = add(tail, "tail_2", 0, 26, -1, -1, 0, 2, 2, 5, at(0, 0, 5));
        add(tail2, "tail_3", 16, 26, -0.5F, -0.5F, 0, 1, 1, 4, at(0, 0, 5));
        add(root, "wing_l", 28, 26, 0, -0.5F, -2.5F, 5, 1, 5, PartPose.offsetAndRotation(3, 15.5F, -1, 0, 0, -0.35F));
        add(root, "wing_r", 28, 26, -5, -0.5F, -2.5F, 5, 1, 5, PartPose.offsetAndRotation(-3, 15.5F, -1, 0, 0, 0.35F));
        return LayerDefinition.create(mesh, 64, 64);
    }

    // ------------------------------------------------------------------ gingerbread bear (64x32)

    public static LayerDefinition gingerbreadBear() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -4, -4, -5, 8, 7, 10, at(0, 17, 0));
        PartDefinition head = add(root, "head", 38, 0, -3, -4, -5, 6, 6, 5, at(0, 15, -5));
        add(head, "snout", 0, 18, -1.5F, -1, -7, 3, 2, 2, PartPose.ZERO);
        add(head, "ear_l", 12, 18, -1, -1, -0.5F, 2, 2, 1, PartPose.offsetAndRotation(2.5F, -4.5F, -2, 0, 0, -0.2F));
        add(head, "ear_r", 12, 18, -1, -1, -0.5F, 2, 2, 1, PartPose.offsetAndRotation(-2.5F, -4.5F, -2, 0, 0, 0.2F));
        add(root, "leg_fl", 20, 18, -1.5F, 0, -1.5F, 3, 4, 3, at(2.5F, 20, -3.5F));
        add(root, "leg_fr", 20, 18, -1.5F, 0, -1.5F, 3, 4, 3, at(-2.5F, 20, -3.5F));
        add(root, "leg_bl", 20, 18, -1.5F, 0, -1.5F, 3, 4, 3, at(2.5F, 20, 3.5F));
        add(root, "leg_br", 20, 18, -1.5F, 0, -1.5F, 3, 4, 3, at(-2.5F, 20, 3.5F));
        add(root, "tail", 34, 18, -1, -1, 0, 2, 2, 2, at(0, 15, 5));
        return LayerDefinition.create(mesh, 64, 32);
    }

    // ------------------------------------------------------------------ marshmallow bunny (64x32)

    public static LayerDefinition marshmallowBunny() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -2.5F, -2.5F, -3.5F, 5, 5, 7, at(0, 19, 0));
        PartDefinition head = add(root, "head", 26, 0, -2.5F, -3, -5, 5, 4, 5, at(0, 17, -3.5F));
        add(head, "ear_l", 0, 14, -1, -6, -0.5F, 2, 6, 1, PartPose.offsetAndRotation(1.2F, -3, -2.5F, 0, 0, 0.12F));
        add(head, "ear_r", 0, 14, -1, -6, -0.5F, 2, 6, 1, PartPose.offsetAndRotation(-1.2F, -3, -2.5F, 0, 0, -0.12F));
        add(root, "leg_fl", 14, 14, -1, 0, -1, 2, 3, 2, at(1.5F, 21, -2.5F));
        add(root, "leg_fr", 14, 14, -1, 0, -1, 2, 3, 2, at(-1.5F, 21, -2.5F));
        add(root, "leg_bl", 24, 14, -1, 0, -2, 2, 3, 4, at(2.2F, 21, 3));
        add(root, "leg_br", 24, 14, -1, 0, -2, 2, 3, 4, at(-2.2F, 21, 3));
        add(root, "tail", 38, 14, -1.5F, -1.5F, 0, 3, 3, 3, at(0, 19, 3.5F));
        return LayerDefinition.create(mesh, 64, 32);
    }

    // ------------------------------------------------------------------ moon moth (64x32)

    public static LayerDefinition moonMoth() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -1.5F, -1.5F, -2.5F, 3, 3, 5, at(0, 20, 0));
        add(root, "abdomen", 0, 19, -1, -1, 0, 2, 2, 4, at(0, 20, 2.5F));
        PartDefinition head = add(root, "head", 18, 0, -1.5F, -1.5F, -3, 3, 3, 3, at(0, 20, -2.5F));
        add(head, "ear_l", 32, 0, -0.5F, -3, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(1, -1.5F, -2.5F, 0.4F, 0, 0.3F));
        add(head, "ear_r", 32, 0, -0.5F, -3, -0.5F, 1, 3, 1, PartPose.offsetAndRotation(-1, -1.5F, -2.5F, 0.4F, 0, -0.3F));
        add(root, "wing_l", 0, 10, 0, -0.5F, -3.5F, 8, 1, 7, PartPose.offsetAndRotation(1.5F, 19.5F, -1, 0, 0, -0.2F));
        add(root, "wing_r", 0, 10, -8, -0.5F, -3.5F, 8, 1, 7, PartPose.offsetAndRotation(-1.5F, 19.5F, -1, 0, 0, 0.2F));
        return LayerDefinition.create(mesh, 64, 32);
    }

    // ------------------------------------------------------------------ candy turtle (64x64)

    public static LayerDefinition candyTurtle() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "shell", 0, 0, -4.5F, -4, -5, 9, 4, 10, at(0, 20, 0));
        add(root, "shell_top", 0, 16, -3, -6, -3.5F, 6, 2, 7, at(0, 20, 0));
        add(root, "belly", 0, 26, -3.5F, 0, -4.5F, 7, 1, 9, at(0, 20, 0));
        add(root, "head", 28, 16, -2, -1.5F, -4, 4, 3, 4, at(0, 21, -5));
        add(root, "leg_fl", 46, 16, -1, 0, -1, 2, 3, 2, at(3.5F, 21, -3.5F));
        add(root, "leg_fr", 46, 16, -1, 0, -1, 2, 3, 2, at(-3.5F, 21, -3.5F));
        add(root, "leg_bl", 46, 16, -1, 0, -1, 2, 3, 2, at(3.5F, 21, 3.5F));
        add(root, "leg_br", 46, 16, -1, 0, -1, 2, 3, 2, at(-3.5F, 21, 3.5F));
        add(root, "tail", 46, 22, -0.5F, -0.5F, 0, 1, 1, 2, at(0, 22, 5));
        return LayerDefinition.create(mesh, 64, 64);
    }

    // ------------------------------------------------------------------ plush kitten (64x32)

    public static LayerDefinition plushKitten() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        add(root, "body", 0, 0, -2.5F, -2.5F, -3.5F, 5, 5, 7, at(0, 19, 0));
        PartDefinition head = add(root, "head", 26, 0, -2.5F, -3.5F, -4, 5, 5, 4, at(0, 17, -3.5F));
        add(head, "snout", 0, 14, -1.5F, -0.5F, -5, 3, 2, 1, PartPose.ZERO);
        add(head, "ear_l", 46, 0, -1, -2, -0.5F, 2, 2, 1, PartPose.offsetAndRotation(1.5F, -3.5F, -2, 0, 0, 0.15F));
        add(head, "ear_r", 46, 0, -1, -2, -0.5F, 2, 2, 1, PartPose.offsetAndRotation(-1.5F, -3.5F, -2, 0, 0, -0.15F));
        add(root, "leg_fl", 10, 14, -1, 0, -1, 2, 3, 2, at(1.5F, 21, -2.5F));
        add(root, "leg_fr", 10, 14, -1, 0, -1, 2, 3, 2, at(-1.5F, 21, -2.5F));
        add(root, "leg_bl", 10, 14, -1, 0, -1, 2, 3, 2, at(1.5F, 21, 2.5F));
        add(root, "leg_br", 10, 14, -1, 0, -1, 2, 3, 2, at(-1.5F, 21, 2.5F));
        add(root, "tail", 20, 14, -0.5F, -0.5F, 0, 1, 1, 6, PartPose.offsetAndRotation(0, 18, 3.5F, 0.5F, 0, 0));
        return LayerDefinition.create(mesh, 64, 32);
    }
}
