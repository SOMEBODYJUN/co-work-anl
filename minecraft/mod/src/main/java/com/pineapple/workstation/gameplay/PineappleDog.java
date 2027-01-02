package com.pineapple.workstation.gameplay;

import com.pineapple.workstation.content.PetHabitat;
import doggytalents.DoggyBlocks;
import doggytalents.DoggyEntityTypes;
import doggytalents.DoggyItems;
import doggytalents.api.feature.DogMode;
import doggytalents.api.feature.DogSize;
import doggytalents.common.entity.Dog;
import doggytalents.common.entity.DogAllyCheck;
import doggytalents.common.entity.texture.DogSkinData;
import doggytalents.common.storage.DogLocationStorage;
import doggytalents.common.util.DogBedUtil;
import doggytalents.common.util.DogUtil;
import doggytalents.common.util.ItemUtil;
import java.util.List;
import java.util.UUID;
import javax.annotation.Nullable;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.EntityArgument;
import net.minecraft.core.BlockPos;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.ClickEvent;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.ProjectileUtil;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.RegisterCommandsEvent;
import net.neoforged.neoforge.event.entity.living.LivingChangeTargetEvent;
import net.neoforged.neoforge.event.entity.player.PlayerEvent;
import net.neoforged.neoforge.event.tick.EntityTickEvent;

/** Commands and owner binding only. DTN drives goals, movement, attacks, care and saving. */
public final class PineappleDog {
    private static final String MARK = "pineapple_companion";
    private static final String BINDING = "pineapple_workstation:companion";
    private static final String ORDER = "pineapple_workstation:target";
    private static final String SKIN = "dafb5bb3ba9c2c19085d0d84c7c9aee472d760a2";
    private static final int RANGE = 24;

    private PineappleDog() {}

    public static void register() {
        NeoForge.EVENT_BUS.addListener(PineappleDog::commands);
        NeoForge.EVENT_BUS.addListener(PineappleDog::welcome);
        NeoForge.EVENT_BUS.addListener(PineappleDog::guardTarget);
        NeoForge.EVENT_BUS.addListener(PineappleDog::finishOrder);
    }

    private static void commands(RegisterCommandsEvent event) {
        var root = Commands.literal("boluo").executes(c -> menu(c.getSource().getPlayerOrException()));
        root.then(Commands.literal("adopt").executes(c -> adopt(c.getSource().getPlayerOrException())));
        for (var action : List.of("active", "peace", "follow", "sit", "status")) {
            root.then(Commands.literal(action).executes(c ->
                    order(c.getSource().getPlayerOrException(), action, null)));
        }
        root.then(Commands.literal("attack").executes(c -> {
            var owner = c.getSource().getPlayerOrException();
            return order(owner, "attack", aimedAt(owner));
        }).then(Commands.argument("target", EntityArgument.entity())
                .requires(s -> s.hasPermission(2))
                .executes(c -> order(c.getSource().getPlayerOrException(), "attack",
                        EntityArgument.getEntity(c, "target")))));
        event.getDispatcher().register(root);
    }

    private static Component button(String name, String action) {
        return Component.literal("〔" + name + "〕").withStyle(s -> s.withColor(ChatFormatting.GOLD)
                .withClickEvent(new ClickEvent(ClickEvent.Action.RUN_COMMAND, "/boluo " + action)));
    }

    private static void welcome(PlayerEvent.PlayerLoggedInEvent event) {
        if (event.getEntity() instanceof ServerPlayer owner && binding(owner) == null) {
            owner.sendSystemMessage(Component.literal("菠萝在等你。按 T 点击 ").append(button("接菠萝回家", "adopt")));
        }
    }

    private static int menu(ServerPlayer owner) {
        if (binding(owner) == null) {
            owner.sendSystemMessage(Component.literal("找一片平地，按 T 点击 ").append(button("接菠萝回家", "adopt")));
        } else {
            owner.sendSystemMessage(Component.literal("菠萝 · 按 T 选择口令\n")
                    .append(button("跟随", "follow")).append(button("坐下", "sit"))
                    .append(button("主动攻击", "active")).append(button("停战", "peace"))
                    .append(button("状态", "status")));
        }
        return 1;
    }

    @Nullable
    private static UUID binding(ServerPlayer owner) {
        var data = owner.getPersistentData().getCompound(Player.PERSISTED_NBT_TAG);
        return data.hasUUID(BINDING) ? data.getUUID(BINDING) : null;
    }

    public static int adopt(ServerPlayer owner) {
        if (owner.isSpectator()) return tell(owner, "旁观者无法领养菠萝。", false);
        if (binding(owner) != null) return order(owner, "status", null);
        var level = owner.serverLevel();
        var dog = DoggyEntityTypes.DOG.get().create(level);
        if (dog == null) return tell(owner, "菠萝还没准备好。", false);
        dog.setDogSize(DogSize.FORTE);
        dog.refreshDimensions();
        dog.moveTo(Vec3.atBottomCenterOf(owner.blockPosition()));
        // Prefer a visible position in front, then try both sides and behind.
        BlockPos spawn = null;
        var ahead = owner.getDirection();
        for (var facing : List.of(ahead, ahead.getClockWise(), ahead.getCounterClockWise(), ahead.getOpposite())) {
            for (int height : new int[]{0, 1, -1}) {
                var pos = owner.blockPosition().relative(facing, 2).above(height);
                if (level.getWorldBorder().isWithinBounds(pos) && DogUtil.wantToTeleportToThePosition(dog, owner, pos)
                        && DogUtil.hasLineOfSightToOwnerAtPos(dog, owner, pos)) {
                    spawn = pos;
                    break;
                }
            }
            if (spawn != null) break;
        }
        if (spawn == null) return tell(owner, "请到空地上，让菠萝身边留出两格空间。", false);

        dog.moveTo(Vec3.atBottomCenterOf(spawn), owner.getYRot() + 180f, 0f);
        dog.addTag(MARK);
        dog.tame(owner);
        dog.maxHealth();
        dog.setDogHunger(dog.getMaxHunger());
        dog.setDogCustomName(Component.literal("菠萝"));
        dog.setDogSkinData(new DogSkinData(SKIN, DogSkinData.Version.VERSION_0));
        dog.setCombatReturnStrategy(Dog.CombatReturnStrategy.FAR);
        dog.setMode(DogMode.DOCILE);
        dog.setOrderedToSit(false);
        if (!level.addFreshEntity(dog)) return tell(owner, "没能接到菠萝，请稍后再试。", false);

        var data = owner.getPersistentData().getCompound(Player.PERSISTED_NBT_TAG);
        data.putUUID(BINDING, dog.getUUID());
        owner.getPersistentData().put(Player.PERSISTED_NBT_TAG, data);
        DogLocationStorage.get(level).getOrCreateData(dog).update(dog);
        var collar = new ItemStack(DoggyItems.WOOL_COLLAR.get());
        ItemUtil.setDyeColorForStack(collar, 0xF18B2D);
        for (var stack : List.of(new ItemStack(CommandWhistle.WHISTLE.get()), new ItemStack(Items.LEAD),
                new ItemStack(DoggyItems.LEATHER_JACKET.get()), collar,
                new ItemStack(DoggyBlocks.FOOD_BOWL.get()), new ItemStack(PetHabitat.DOG_HOUSE_KIT.get()),
                DogBedUtil.createItemStackForced(Blocks.SPRUCE_PLANKS, Blocks.ORANGE_WOOL),
                new ItemStack(DoggyItems.WHISTLE.get()), new ItemStack(Items.COOKED_BEEF, 8))) {
            if (!owner.addItem(stack)) owner.drop(stack, false);
        }
        owner.sendSystemMessage(Component.literal("菠萝到家啦！指令哨右键指定目标，潜行右键停战。"));
        return menu(owner);
    }

    static void whistle(ServerPlayer owner) {
        if (owner.isShiftKeyDown()) {
            order(owner, "peace", null);
            return;
        }
        var target = aimedAt(owner);
        if (target == null || target.getTags().contains(MARK)) menu(owner);
        else order(owner, "attack", target);
    }

    @Nullable
    private static Entity aimedAt(ServerPlayer owner) {
        var eye = owner.getEyePosition();
        // Clip against blocks first. A server-side ray never orders an attack
        // through a wall or implicitly selects a second entity behind an ally.
        var end = owner.pick(RANGE, 1f, false).getLocation();
        var hit = ProjectileUtil.getEntityHitResult(owner.level(), owner, eye, end,
                owner.getBoundingBox().expandTowards(end.subtract(eye)).inflate(1),
                e -> e instanceof LivingEntity && e.isAlive() && e.isPickable() && !e.isSpectator(), 0.1f);
        return hit == null ? null : hit.getEntity();
    }

    private static int order(ServerPlayer owner, String action, @Nullable Entity target) {
        var id = binding(owner);
        if (id == null) return menu(owner);
        var loaded = owner.serverLevel().getEntity(id);
        if (!(loaded instanceof Dog dog) || !dog.isAlive() || !dog.isOwnedBy(owner) || !dog.getTags().contains(MARK)) {
            var data = DogLocationStorage.get(owner.serverLevel()).getData(id);
            if (data != null && owner.getUUID().equals(data.getOwnerId())
                    && data.getDimension() != null && data.getPos() != null) {
                return tell(owner, "菠萝上次在 " + data.getDimension().location() + " "
                        + BlockPos.containing(data.getPos()).toShortString() + "。请先靠近菠萝。", false);
            }
            return tell(owner, "菠萝暂时不在身边，请检查犬床或追踪器。", false);
        }
        if (action.equals("status")) return status(owner, dog);
        if (owner.isSpectator()) return tell(owner, "旁观者无法下达口令。", false);
        if (dog.isDefeated()) return tell(owner, "菠萝受伤了，先帮忙包扎吧。", false);
        if (action.equals("attack")) return attack(owner, dog, target);
        if (action.equals("active") && dog.isLeashed())
            return tell(owner, "请先解开菠萝的牵绳。", false);
        if (!action.equals("peace") && owner.distanceToSqr(dog) > 64 * 64)
            return tell(owner, "请靠近菠萝再下达口令。", false);

        dog.getPersistentData().remove(ORDER);
        dog.setMode(action.equals("active") ? DogMode.BERSERKER : DogMode.DOCILE);
        dog.dogAi.stopPineappleCombat();
        if (!action.equals("peace")) {
            dog.clearDogSitOverridePos();
            dog.setOrderedToSit(action.equals("sit"));
        }
        if (action.equals("follow")) dog.dogAi.requestFollow();
        return tell(owner, switch (action) {
            case "active" -> "菠萝会主动攻击附近的敌对生物。";
            case "follow" -> "菠萝，跟我来。";
            case "sit" -> "菠萝，坐下。";
            default -> "菠萝已停战，不再追击。";
        }, true);
    }

    private static int attack(ServerPlayer owner, Dog dog, @Nullable Entity entity) {
        if (!(entity instanceof LivingEntity target) || !target.isAlive() || !target.isAttackable()
                || target.isSpectator() || target.level() != owner.level() || target == owner
                || target == dog || DogAllyCheck.isAlliedToDog(dog, target, owner)
                || (target instanceof Player other && (other.isCreative() || !owner.canHarmPlayer(other))))
            return tell(owner, "请瞄准可攻击的目标。", false);
        if (owner.distanceToSqr(target) > RANGE * RANGE || owner.distanceToSqr(dog) > RANGE * RANGE
                || dog.distanceToSqr(target) >= 32 * 32 || !owner.hasLineOfSight(target))
            return tell(owner, "看不到目标，或距离太远。", false);
        if (dog.isLeashed()) return tell(owner, "请先解开菠萝的牵绳。", false);
        var previousMode = dog.getMode();
        dog.setMode(DogMode.TACTICAL);
        if (!dog.wantsToAttack(target, owner) || !dog.canAttack(target)) {
            dog.setMode(previousMode);
            return tell(owner, "菠萝无法攻击这个目标。", false);
        }
        dog.dogAi.stopPineappleCombat();
        dog.clearDogSitOverridePos();
        dog.setOrderedToSit(false);
        dog.getPersistentData().putUUID(ORDER, target.getUUID());
        // The 1.19.4 setter returns false even for a successful order.
        dog.dogAttackManager.setDogTaticalTarget(target);
        if (dog.getTarget() != target) {
            peace(dog);
            return tell(owner, "目标已失效。", false);
        }
        return tell(owner, "菠萝，追击 " + target.getName().getString() + "！", true);
    }

    private static void guardTarget(LivingChangeTargetEvent event) {
        if (!(event.getEntity() instanceof Dog dog) || !dog.getTags().contains(MARK)) return;
        var target = event.getNewAboutToBeSetTarget();
        if (target == null) return;
        var order = dog.getPersistentData();
        if (!dog.getMode().shouldAttack() || dog.isOrderedToSit() || dog.isLeashed()
                || DogAllyCheck.isAlliedToDog(dog, target)
                || (dog.getMode() == DogMode.BERSERKER && !(target instanceof Enemy))
                || (order.hasUUID(ORDER) && !order.getUUID(ORDER).equals(target.getUUID()))) {
            event.setCanceled(true);
        }
    }

    private static void finishOrder(EntityTickEvent.Post event) {
        if (!(event.getEntity() instanceof Dog dog) || dog.level().isClientSide || !dog.getTags().contains(MARK)) return;
        if (dog.isDefeated()) {
            dog.getPersistentData().remove(ORDER);
            return;
        }
        if (dog.getTarget() != null && (dog.isLeashed() || dog.isOrderedToSit() || !dog.getMode().shouldAttack())) {
            peace(dog);
        } else if (dog.getPersistentData().hasUUID(ORDER)) {
            // The DTN GUI can supersede a single-target order.
            if (dog.getMode() != DogMode.TACTICAL) dog.getPersistentData().remove(ORDER);
            else if (dog.getTarget() == null || !dog.getTarget().isAlive()) peace(dog);
        }
    }

    private static void peace(Dog dog) {
        dog.getPersistentData().remove(ORDER);
        dog.setMode(DogMode.DOCILE);
        dog.dogAi.stopPineappleCombat();
    }

    private static int status(ServerPlayer owner, Dog dog) {
        String target = dog.getTarget() == null ? "无" : dog.getTarget().getName().getString();
        var message = "菠萝 · " + (dog.isDefeated() ? "受伤" : dog.isOrderedToSit() ? "坐下" : "站立")
                + (dog.isLeashed() ? " · 牵绳" : "") + " · " + dog.getMode().getSaveName()
                + " · 目标 " + target + " · 生命 " + Math.round(dog.getHealth())
                + " · " + dog.blockPosition().toShortString();
        owner.sendSystemMessage(Component.literal(message));
        return 1;
    }

    private static int tell(ServerPlayer owner, String message, boolean success) {
        owner.displayClientMessage(Component.literal(message).withStyle(
                success ? ChatFormatting.GOLD : ChatFormatting.YELLOW), true);
        return success ? 1 : 0;
    }
}
