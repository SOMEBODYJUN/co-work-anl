package com.pineapple.workstation.reed;

import com.pineapple.workstation.PineappleWorkstation;
import doggytalents.common.entity.Dog;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.core.registries.Registries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.level.ClipContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.material.PushReaction;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.neoforge.fluids.FluidType;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredRegister;

/** The two mouths share a single hollow chest and one impact. Aimed by sound, screened by pillars. */
public final class ReedBeast extends Entity {
    private static final DeferredRegister<EntityType<?>> TYPES =
            DeferredRegister.create(Registries.ENTITY_TYPE, PineappleWorkstation.ID);
    static final DeferredHolder<EntityType<?>, EntityType<ReedBeast>> TYPE = TYPES.register(
            "reed_beast", id -> EntityType.Builder.<ReedBeast>of(ReedBeast::new, MobCategory.MISC)
                    .sized(1.25f, 2.35f).eyeHeight(1.83f).fireImmune().noSummon()
                    .clientTrackingRange(5).build(id.toString()));

    static final int WATCH = 0, RAISE = 1, STRIKE = 2, LISTEN = 3, REST = 4;
    private static final EntityDataAccessor<Integer> PHASE =
            SynchedEntityData.defineId(ReedBeast.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Long> SINCE =
            SynchedEntityData.defineId(ReedBeast.class, EntityDataSerializers.LONG);
    private static final EntityDataAccessor<Boolean> LOUD =
            SynchedEntityData.defineId(ReedBeast.class, EntityDataSerializers.BOOLEAN);
    private BlockPos site = BlockPos.ZERO;
    private long dogReady, ambientReady;

    public static void register(IEventBus bus) {
        TYPES.register(bus);
    }

    public static ReedBeast spawn(ServerLevel level, BlockPos origin) {
        BlockPos foot = origin.offset(0, 1, 31);
        for (ReedBeast beast : level.getEntitiesOfClass(ReedBeast.class, new AABB(foot))) {
            if (beast.site.equals(origin)) return beast;
        }
        ReedBeast beast = new ReedBeast(TYPE.get(), level);
        beast.site = origin.immutable();
        beast.moveTo(Vec3.atBottomCenterOf(foot));
        if (!level.addFreshEntity(beast)) throw new IllegalStateException("Cannot place reed_beast at " + foot);
        return beast;
    }

    private ReedBeast(EntityType<? extends ReedBeast> type, Level level) {
        super(type, level);
        setNoGravity(true);
    }

    @Override public boolean canBeCollidedWith() { return true; }
    @Override public boolean isPickable() { return true; }
    @Override public boolean isPushedByFluid(FluidType type) { return false; }
    @Override public boolean canUsePortal(boolean passengers) { return false; }
    @Override public PushReaction getPistonPushReaction() { return PushReaction.IGNORE; }
    @Override public AABB getBoundingBoxForCulling() {
        return getBoundingBox().inflate(1.4, 0, 1.4).expandTowards(0, 1.65, 0);
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder builder) {
        builder.define(PHASE, WATCH).define(SINCE, 0L).define(LOUD, false);
    }

    int phase() { return entityData.get(PHASE); }
    long elapsed() { return level().getGameTime() - entityData.get(SINCE); }
    boolean loud() { return entityData.get(LOUD); }
    int windup() { return loud() ? 22 : 34; }
    int respite() { return loud() ? 27 : 62; }

    private void enter(int phase) {
        entityData.set(PHASE, phase);
        entityData.set(SINCE, level().getGameTime());
    }

    @Override
    protected void addAdditionalSaveData(CompoundTag tag) {
        tag.putLong("ReedSite", site.asLong());
        tag.putLong("DogReady", dogReady);
        tag.putLong("AmbientReady", ambientReady);
        // Never resume an armed strike without giving the player a full warning after loading.
        int phase = phase();
        if (phase == LISTEN || phase == REST) {
            tag.putInt("ReedPose", phase);
            tag.putLong("PoseSince", entityData.get(SINCE));
        }
    }

    @Override
    protected void readAdditionalSaveData(CompoundTag tag) {
        site = BlockPos.of(tag.getLong("ReedSite"));
        dogReady = tag.getLong("DogReady");
        ambientReady = tag.getLong("AmbientReady");
        int pose = tag.getInt("ReedPose");
        if (pose == LISTEN || pose == REST) {
            entityData.set(PHASE, pose);
            entityData.set(SINCE, tag.getLong("PoseSince"));
        }
    }

    @Override
    public void tick() {
        super.tick();
        if (!(level() instanceof ServerLevel server)) return;
        long now = server.getGameTime();
        if (phase() == WATCH && tickCount % 4 != 0) return;
        if (phase() == REST && tickCount % 20 != 0) return;
        int mode = ReedSite.mode(server, site);
        if (mode == 2) {
            if (phase() != REST) {
                enter(REST);
                ReedSite.voice(server, blockPosition().above(), "rest", 0.85f, 0.77f);
            }
            return;
        }
        if (phase() == REST) enter(WATCH);
        boolean angry = mode == 1 || mode == 3 || mode == 4;
        if (angry != loud()) {
            entityData.set(LOUD, angry);
            // A missing cup changes the reach. Do not shorten a warning already in progress.
            if (phase() == RAISE) enter(WATCH);
        }
        long age = elapsed();
        switch (phase()) {
            case WATCH -> watch(server, now);
            case RAISE -> {
                if (age >= windup()) strike(server);
                else if (age >= 8 && age < windup() - 3 && now >= dogReady && age % 2 == 0)
                    hearDog(server, now);
            }
            case STRIKE -> { if (age >= (angry ? 26 : 37)) enter(WATCH); }
            case LISTEN -> { if (age >= respite()) enter(WATCH); }
        }
    }

    private void watch(ServerLevel server, long now) {
        boolean near = false;
        for (ServerPlayer player : server.players()) {
            if (!player.isAlive() || player.isSpectator() || distanceToSqr(player) > 12 * 12) continue;
            near = true;
            if (exposed(server, player)) {
                enter(RAISE);
                ReedSite.voice(server, blockPosition().above(), "wake", 0.87f, loud() ? 1.16f : 0.91f);
                ambientReady = now + 110;
                return;
            }
        }
        if (near && now >= ambientReady) {
            ReedSite.voice(server, blockPosition().above(), "hollow", 0.56f, loud() ? 1.11f : 0.83f);
            ambientReady = now + 135 + random.nextInt(56);
        }
    }

    private boolean exposed(ServerLevel server, ServerPlayer player) {
        double reach = loud() ? 6.65 : 5.5;
        if (!player.isAlive() || player.isSpectator() || Math.abs(player.getY() - getY()) > 1.6
                || player.position().subtract(position()).horizontalDistanceSqr() > reach * reach) return false;
        Vec3 throat = position().add(0, 1.19, 0);
        return server.clip(new ClipContext(throat, player.getBoundingBox().getCenter(),
                ClipContext.Block.COLLIDER, ClipContext.Fluid.NONE, this)).getType() == HitResult.Type.MISS;
    }

    private void hearDog(ServerLevel server, long now) {
        for (ServerPlayer player : server.players()) {
            if (!exposed(server, player)) continue;
            Dog dog = ReedSite.partner(player);
            if (dog == null || dog.distanceToSqr(player) > 4 * 4 || !player.hasLineOfSight(dog)) continue;
            // Briefly look up. Do not take over navigation, goal selection or the owner's whistle.
            dog.getLookControl().setLookAt(this, 45f, 35f);
            ReedSite.voice(server, dog.blockPosition(), "dog", 0.95f, 1.04f);
            server.sendParticles(ParticleTypes.NOTE, dog.getX(), dog.getEyeY() + 0.4, dog.getZ(),
                    1, 0, 0, 0, 0);
            dogReady = now + 160;
            enter(LISTEN);
            return;
        }
    }

    private void strike(ServerLevel server) {
        enter(STRIKE);
        ReedSite.voice(server, blockPosition().above(), "strike", 1.0f, loud() ? 0.79f : 1.06f);
        for (int side : new int[] {-1, 1}) {
            server.sendParticles(ParticleTypes.GUST, getX(), getY() + 1.19, getZ() + side * 0.37,
                    2, 0.15, 0.09, 0.1, 0.02);
        }
        // Re-test the whole chamber on contact, including the person who raised the alarm.
        for (ServerPlayer player : server.players()) {
            if (!exposed(server, player) || player.isCreative()) continue;
            if (player.hurt(damageSources().magic(), loud() ? 5f : 3f)) {
                player.knockback(loud() ? 0.72 : 0.42, getX() - player.getX(), getZ() - player.getZ());
                player.hurtMarked = true;
            }
        }
    }
}
