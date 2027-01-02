package com.pineapple.workstation.reed;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.pineapple.workstation.PineappleWorkstation;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.EntityRenderer;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;

/** Coordinates in sixteenths, origin at the sole, north = -Z. The second throat faces the return path. */
@EventBusSubscriber(modid = PineappleWorkstation.ID, value = Dist.CLIENT)
public final class ReedBeastRenderer extends EntityRenderer<ReedBeast> {
    private static final ResourceLocation SKIN = ResourceLocation.fromNamespaceAndPath(
            PineappleWorkstation.ID, "textures/entity/reed_beast.png");
    private static final ModelLayerLocation LAYER = new ModelLayerLocation(
            ResourceLocation.fromNamespaceAndPath(PineappleWorkstation.ID, "reed_beast"), "main");

    @SubscribeEvent
    public static void layers(EntityRenderersEvent.RegisterLayerDefinitions event) {
        event.registerLayerDefinition(LAYER, ReedBeastRenderer::model);
    }

    @SubscribeEvent
    public static void renderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ReedBeast.TYPE.get(), ReedBeastRenderer::new);
    }

    private final ModelPart root;
    private final ModelPart north;
    private final ModelPart south;
    private final ModelPart clapper;

    private ReedBeastRenderer(EntityRendererProvider.Context context) {
        super(context);
        root = context.bakeLayer(LAYER);
        north = root.getChild("north");
        south = root.getChild("south");
        clapper = root.getChild("clapper");
    }

    @Override public ResourceLocation getTextureLocation(ReedBeast beast) { return SKIN; }

    static LayerDefinition model() {
        MeshDefinition mesh = new MeshDefinition();
        PartDefinition root = mesh.getRoot();
        // Stepped lacquer plinth, mortised fork and a real opening through both faces.
        root.addOrReplaceChild("stand", CubeListBuilder.create()
                .texOffs(0, 0).addBox(-10, -3, -10, 20, 3, 20)
                .texOffs(0, 44).addBox(-9, -4, -9, 18, 1, 18)
                .texOffs(0, 24).addBox(-8, -7, -8, 16, 3, 16)
                .texOffs(68, 24).addBox(-6, -12, -6, 12, 5, 12)
                .texOffs(0, 64).addBox(-11, -15, -4, 22, 4, 8)
                .texOffs(80, 0).addBox(-10.75f, -26, -3, 6, 14, 6)
                .texOffs(80, 0).addBox(4.75f, -26, -3, 6, 14, 6)
                .texOffs(0, 64).addBox(-11, -27, -4, 22, 4, 8)
                .texOffs(54, 92).addBox(-1.5f, -26.5f, -5, 3, 3, 3)
                .texOffs(54, 92).addBox(-1.5f, -26.5f, 2, 3, 3, 3), PartPose.ZERO);
        root.addOrReplaceChild("clapper", CubeListBuilder.create()
                .texOffs(35, 92).addBox(-0.5f, 0, -0.5f, 1, 4, 1)
                .texOffs(104, 0).addBox(-2, 2.5f, -2, 4, 6, 4),
                PartPose.offset(0, -24, 0));
        head(root, "north", -8);
        head(root, "south", 8);
        return LayerDefinition.create(mesh, 128, 128);
    }

    private static void head(PartDefinition root, String name, int x) {
        PartDefinition head = root.addOrReplaceChild(name, CubeListBuilder.create()
                .texOffs(72, 44).addBox(-6, -7, -5, 12, 10, 10)
                .texOffs(64, 64).addBox(-4.5f, -3, -10, 9, 4, 6)
                .texOffs(40, 78).addBox(-5.5f, -7.5f, -6, 11, 2, 3)
                .texOffs(68, 92).addBox(-4, -3.5f, -11, 3, 2, 2)
                .texOffs(68, 92).addBox(1, -3.5f, -11, 3, 2, 2)
                .texOffs(50, 92).addBox(-4.2f, 0.5f, -9.7f, 1, 2, 1)
                .texOffs(50, 92).addBox(3.2f, 0.5f, -9.7f, 1, 2, 1)
                .texOffs(108, 65).addBox(-5.5f, -6.4f, -6.4f, 4, 4, 2)
                .texOffs(108, 65).addBox(1.5f, -6.4f, -6.4f, 4, 4, 2),
                PartPose.offset(x, -29, 0));
        head.addOrReplaceChild("eyes", CubeListBuilder.create()
                .texOffs(40, 92).addBox(-5, -5.9f, -7, 3, 3, 1)
                .texOffs(40, 92).addBox(2, -5.9f, -7, 3, 3, 1), PartPose.ZERO);
        PartDefinition jaw = head.addOrReplaceChild("jaw", CubeListBuilder.create()
                .texOffs(0, 78).addBox(-4.5f, 0, -10, 9, 2, 10),
                PartPose.offset(0, 1.45f, -1));
        PartDefinition tongue = jaw.addOrReplaceChild("tongue", CubeListBuilder.create()
                .texOffs(68, 76).addBox(-2, -0.65f, -7, 4, 1, 7), PartPose.offset(0, 0, -4));
        tongue.addOrReplaceChild("tip", CubeListBuilder.create()
                .texOffs(80, 92).addBox(-2, -0.65f, -3, 4, 1, 3), PartPose.offset(0, 0, -6.5f));
        antler(head, "left", -1);
        antler(head, "right", 1);
    }

    private static void antler(PartDefinition head, String name, int side) {
        head.addOrReplaceChild(name + "_ear", CubeListBuilder.create()
                .texOffs(96, 65).addBox(-1.5f, -4.5f, -1, 3, 5, 2),
                PartPose.offsetAndRotation(5.3f * side, -3.1f, 2, -0.42f, 0, side * 1.07f));
        PartDefinition burr = head.addOrReplaceChild(name, CubeListBuilder.create()
                .texOffs(96, 92).addBox(-2, -1.6f, -2, 4, 2, 4)
                .texOffs(0, 92).addBox(-1.5f, -8.5f, -1.5f, 3, 8, 3),
                PartPose.offsetAndRotation(3.6f * side, -6.6f, 1, 0, 0, side * 0.32f));
        PartDefinition beam = burr.addOrReplaceChild("beam", CubeListBuilder.create()
                .texOffs(14, 92).addBox(-1, -6.5f, -1, 2, 7, 2),
                PartPose.offsetAndRotation(0, -8, 0, -0.39f, 0, side * 0.42f));
        tine(burr, "brow", -4.4f, 0.92f, -side * 0.32f);
        tine(beam, "palm", -3.8f, 0.29f, side * 0.83f);
        tine(beam, "crown", -6f, 0.44f, -side * 0.52f);
    }

    private static void tine(PartDefinition parent, String name, float y, float tilt, float fan) {
        PartDefinition fork = parent.addOrReplaceChild(name, CubeListBuilder.create()
                .texOffs(24, 92).addBox(-1, -4.5f, -1, 2, 5, 2),
                PartPose.offsetAndRotation(0, y, 0, tilt, 0, fan));
        fork.addOrReplaceChild("ivory", CubeListBuilder.create()
                .texOffs(35, 92).addBox(-0.5f, -3.5f, -0.5f, 1, 4, 1),
                PartPose.offsetAndRotation(0, -4.2f, 0, 0.23f, 0, -0.31f * fan));
    }

    private static float ease(float x) {
        x = Mth.clamp(x, 0, 1);
        return x * x * (3 - 2 * x);
    }

    // lift raises the rack, snap thrusts the tongue, fold settles the antlers across the snout.
    record Pose(float lift, float snap, float fold, float swing) {}

    static Pose pose(int phase, float age, int windup, int respite, float sway) {
        float lift = 0, snap = 0, fold = 0, swing = 0.06f * sway;
        switch (phase) {
            case ReedBeast.RAISE -> {
                snap = ease((age - windup + 3) / 3);
                lift = ease(age / (windup - 5)) * (1 - snap);
                swing = -0.92f * lift + 1.2f * snap;
            }
            case ReedBeast.STRIKE -> {
                snap = 1 - ease((age - 1) / 10);
                swing = 1.2f * Mth.cos(age * 0.56f) * (1 - ease(age / 22));
            }
            case ReedBeast.LISTEN -> {
                fold = 0.75f * ease(age / 6) * (1 - ease((age - respite + 8) / 8));
                swing = 0;
            }
            case ReedBeast.REST -> {
                fold = ease(age / 14);
                swing = 0;
            }
        }
        return new Pose(lift, snap, fold, swing);
    }

    static void poseHead(ModelPart head, float yaw, Pose pose, float sway) {
        float lift = pose.lift(), snap = pose.snap(), fold = pose.fold();
        head.yRot = yaw + 0.59f - 0.38f * lift + 0.08f * sway;
        head.xRot = -0.11f - 0.36f * lift + 0.46f * snap + 0.51f * fold + 0.025f * sway;
        float pitch = 0.42f - 0.12f * lift + 0.48f * fold - 0.15f * snap;
        head.getChild("left").xRot = pitch;
        head.getChild("right").xRot = pitch;
        ModelPart jaw = head.getChild("jaw");
        jaw.xRot = 0.07f + 0.61f * lift + 0.30f * snap - 0.07f * fold;
        ModelPart tongue = jaw.getChild("tongue");
        tongue.xRot = 0.15f - 0.22f * lift - 0.41f * snap;
        tongue.z = -4 + 1.7f * fold - 3.5f * snap;
        tongue.getChild("tip").xRot = 0.72f + 0.25f * lift - 0.79f * snap;
        head.getChild("eyes").visible = fold < 0.5f;
    }

    @Override
    public void render(ReedBeast beast, float yaw, float partial, PoseStack stack,
                       MultiBufferSource buffers, int light) {
        float age = Math.max(0, beast.elapsed() + partial);
        float sway = beast.phase() == ReedBeast.REST ? 0 : Mth.sin((beast.tickCount + partial) * 0.079f);
        Pose pose = pose(beast.phase(), age, beast.windup(), beast.respite(), sway);
        clapper.xRot = pose.swing();
        poseHead(north, 0, pose, sway);
        poseHead(south, Mth.PI, pose, -sway);
        stack.pushPose();
        stack.scale(-1, -1, 1);
        VertexConsumer consumer = buffers.getBuffer(RenderType.entityCutoutNoCull(SKIN));
        // The sockets remain dark wood. Only the two inlaid pupils catch light in the warning.
        boolean gleam = beast.phase() == ReedBeast.RAISE || (beast.phase() == ReedBeast.STRIKE && age < 5);
        north.getChild("eyes").skipDraw = gleam;
        south.getChild("eyes").skipDraw = gleam;
        root.render(stack, consumer, light, OverlayTexture.NO_OVERLAY);
        if (gleam) {
            pupils(north, stack, consumer);
            pupils(south, stack, consumer);
        }
        stack.popPose();
        super.render(beast, yaw, partial, stack, buffers, light);
    }

    private static void pupils(ModelPart head, PoseStack stack, VertexConsumer consumer) {
        stack.pushPose();
        head.translateAndRotate(stack);
        ModelPart eyes = head.getChild("eyes");
        eyes.skipDraw = false;
        eyes.render(stack, consumer, LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY);
        stack.popPose();
    }
}
