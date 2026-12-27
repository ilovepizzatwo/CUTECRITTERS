package com.cutecritters.client;

import com.cutecritters.entity.CritterEntity;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;

import java.util.NoSuchElementException;

/**
 * One model class for every hand-made critter. The parts are found by name (all optional):
 * head (with ear_l / ear_r inside it), tail, leg_fl / leg_fr / leg_bl / leg_br, wing_l / wing_r.
 * The animation is the same for all: the head looks around, the legs walk, the tail wags,
 * the ears and wings flutter.
 */
public class CritterPartsModel<T extends CritterEntity> extends EntityModel<T> {
    private final ModelPart root;
    private final ModelPart head;
    private final ModelPart tail;
    private final ModelPart earL;
    private final ModelPart earR;
    private final ModelPart wingL;
    private final ModelPart wingR;
    private final ModelPart legFl;
    private final ModelPart legFr;
    private final ModelPart legBl;
    private final ModelPart legBr;
    private final float tailBase;
    private final float earLBase;
    private final float earRBase;
    private final float wingLBase;
    private final float wingRBase;

    public CritterPartsModel(ModelPart root) {
        this.root = root;
        this.head = find(root, "head");
        this.tail = find(root, "tail");
        this.earL = find(this.head, "ear_l");
        this.earR = find(this.head, "ear_r");
        this.wingL = find(root, "wing_l");
        this.wingR = find(root, "wing_r");
        this.legFl = find(root, "leg_fl");
        this.legFr = find(root, "leg_fr");
        this.legBl = find(root, "leg_bl");
        this.legBr = find(root, "leg_br");
        this.tailBase = this.tail == null ? 0.0F : this.tail.xRot;
        this.earLBase = this.earL == null ? 0.0F : this.earL.zRot;
        this.earRBase = this.earR == null ? 0.0F : this.earR.zRot;
        this.wingLBase = this.wingL == null ? 0.0F : this.wingL.zRot;
        this.wingRBase = this.wingR == null ? 0.0F : this.wingR.zRot;
    }

    private static ModelPart find(ModelPart parent, String name) {
        if (parent == null) {
            return null;
        }
        try {
            return parent.getChild(name);
        } catch (NoSuchElementException e) {
            return null;
        }
    }

    @Override
    public void setupAnim(T entity, float limbSwing, float limbSwingAmount, float ageInTicks,
                          float netHeadYaw, float headPitch) {
        if (this.head != null) {
            this.head.yRot = netHeadYaw * ((float) Math.PI / 180.0F);
            this.head.xRot = headPitch * ((float) Math.PI / 180.0F);
        }
        boolean wrong = entity.isCreepy();
        if (wrong && this.head != null) {
            // the head hangs to one side and stares past you
            this.head.zRot = 0.55F + Mth.sin(ageInTicks * 0.03F) * 0.05F;
            this.head.xRot += 0.2F;
        }
        float swing = Mth.cos(limbSwing * 0.6662F) * (wrong ? 0.6F : 1.2F) * limbSwingAmount;
        if (this.legFl != null) {
            this.legFl.xRot = swing;
        }
        if (this.legBr != null) {
            this.legBr.xRot = swing;
        }
        if (this.legFr != null) {
            this.legFr.xRot = -swing;
        }
        if (this.legBl != null) {
            this.legBl.xRot = -swing;
        }
        if (this.tail != null) {
            this.tail.yRot = wrong ? 0.0F
                    : Mth.sin(ageInTicks * 0.12F) * 0.25F + Mth.cos(limbSwing * 0.6662F) * 0.3F * limbSwingAmount;
            this.tail.xRot = wrong ? this.tailBase + 0.5F : this.tailBase;
        }
        float earFlap = wrong ? -0.5F : Mth.sin(ageInTicks * 0.09F) * 0.06F + limbSwingAmount * 0.25F;
        if (this.earL != null) {
            this.earL.zRot = this.earLBase - earFlap;
        }
        if (this.earR != null) {
            this.earR.zRot = this.earRBase + earFlap;
        }
        boolean airborne = !entity.onGround();
        float flap = Mth.sin(ageInTicks * (airborne ? 1.1F : 0.12F)) * (airborne ? 0.7F : 0.1F);
        if (this.wingL != null) {
            this.wingL.zRot = this.wingLBase + flap;
        }
        if (this.wingR != null) {
            this.wingR.zRot = this.wingRBase - flap;
        }
    }

    @Override
    public void renderToBuffer(PoseStack poseStack, VertexConsumer buffer, int packedLight, int packedOverlay,
                               float red, float green, float blue, float alpha) {
        this.root.render(poseStack, buffer, packedLight, packedOverlay, red, green, blue, alpha);
    }
}
