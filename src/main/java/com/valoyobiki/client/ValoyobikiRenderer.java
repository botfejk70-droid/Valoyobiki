package com.valoyobiki.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.math.Axis;
import net.minecraft.Util;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.BlockEntityWithoutLevelRenderer;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderDispatcher;
import net.minecraft.client.renderer.texture.TextureAtlas;
import net.minecraft.client.resources.model.BakedModel;
import net.minecraft.client.resources.model.ModelResourceLocation;
import net.minecraft.client.model.geom.EntityModelSet;
import net.minecraft.world.item.ItemDisplayContext;
import net.minecraft.world.item.ItemStack;

/**
 * Real-time 3D renderer for Valoyobiki. It is used in every display context (inventory, first person,
 * third person, dropped on the ground, item frames, head slot) because the item model is
 * {@code builtin/entity}.
 *
 * The pliers are built from three baked JSON models: the head (disc + pivot boss) and two handle arms.
 * Like in the reference video, the head and one handle stay put while the other handle keeps orbiting
 * around the pivot screw, a continuous 360 degree rotation. The angle is derived from the wall clock, so
 * it is perfectly smooth at any frame rate and costs three small model draws per frame.
 */
public class ValoyobikiRenderer extends BlockEntityWithoutLevelRenderer {

    /** Y of the pivot screw in model space (1/16 blocks). Must match PIVOT_Y in tools/generate_assets.py. */
    private static final float PIVOT_Y = 13.0f / 16.0f;
    private static final float PIVOT_XZ = 0.5f;

    /** Time for one full revolution of the moving handle. */
    private static final long PERIOD_MS = 2400L;
    /** Resting spread of the handles (degrees from the vertical axis, per handle). */
    private static final float REST_ANGLE = 12.0f;

    public ValoyobikiRenderer(BlockEntityRenderDispatcher dispatcher, EntityModelSet modelSet) {
        super(dispatcher, modelSet);
    }

    @Override
    public void renderByItem(ItemStack stack, ItemDisplayContext context, PoseStack poseStack,
                             MultiBufferSource buffer, int packedLight, int packedOverlay) {
        Minecraft mc = Minecraft.getInstance();
        BakedModel head = mc.getModelManager().getModel(ValoyobikiClient.HEAD);
        BakedModel handleA = mc.getModelManager().getModel(ValoyobikiClient.HANDLE_A);
        BakedModel handleB = mc.getModelManager().getModel(ValoyobikiClient.HANDLE_B);

        // 0..360, constant angular speed, no jumps at the wrap-around
        float orbit = (Util.getMillis() % PERIOD_MS) * (360.0f / PERIOD_MS);

        VertexConsumer consumer = buffer.getBuffer(RenderType.entityCutout(TextureAtlas.LOCATION_BLOCKS));

        poseStack.pushPose();
        // put the pivot screw into the centre of the model space so display transforms act around it
        poseStack.translate(0.0f, 0.5f - PIVOT_Y, 0.0f);

        draw(mc, head, stack, consumer, poseStack, packedLight, packedOverlay);

        poseStack.pushPose();
        rotateAroundPivot(poseStack, REST_ANGLE);
        draw(mc, handleA, stack, consumer, poseStack, packedLight, packedOverlay);
        poseStack.popPose();

        poseStack.pushPose();
        rotateAroundPivot(poseStack, -REST_ANGLE + orbit);
        draw(mc, handleB, stack, consumer, poseStack, packedLight, packedOverlay);
        poseStack.popPose();

        poseStack.popPose();
    }

    private static void rotateAroundPivot(PoseStack poseStack, float degrees) {
        poseStack.translate(PIVOT_XZ, PIVOT_Y, PIVOT_XZ);
        poseStack.mulPose(Axis.ZP.rotationDegrees(degrees));
        poseStack.translate(-PIVOT_XZ, -PIVOT_Y, -PIVOT_XZ);
    }

    private static void draw(Minecraft mc, BakedModel model, ItemStack stack, VertexConsumer consumer,
                             PoseStack poseStack, int light, int overlay) {
        mc.getItemRenderer().renderModelLists(model, stack, light, overlay, poseStack, consumer);
    }
}
