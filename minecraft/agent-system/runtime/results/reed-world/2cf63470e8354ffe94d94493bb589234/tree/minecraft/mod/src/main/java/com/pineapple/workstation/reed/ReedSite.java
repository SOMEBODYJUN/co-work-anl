package com.pineapple.workstation.reed;

import com.pineapple.workstation.PineappleWorkstation;
import doggytalents.common.entity.Dog;
import java.util.HashMap;
import java.util.Map;
import javax.annotation.Nullable;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.Commands;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderLookup;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.core.registries.Registries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.Tag;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.CustomData;
import net.minecraft.world.item.component.ItemLore;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.material.PushReaction;
import net.minecraft.world.level.saveddata.SavedData;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.HitResult;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.RegisterCommandsEvent;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredBlock;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

/** One registry for all instances in this dimension. The object is stamped with both world and site. */
public final class ReedSite extends SavedData {
    static final String NS = PineappleWorkstation.ID;
    static final BlockPos PHONE = new BlockPos(-3, 2, 4);
    static final BlockPos TABLE = new BlockPos(0, 1, 38);
    static final BlockPos PAIR = new BlockPos(-10, 1, 34);
    private static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(NS);
    private static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(NS);
    private static final DeferredRegister<SoundEvent> VOICES = DeferredRegister.create(Registries.SOUND_EVENT, NS);
    private static final Map<String, DeferredHolder<SoundEvent, SoundEvent>> SOUNDS = new HashMap<>();
    static final DeferredBlock<ReedDesk> DESK = BLOCKS.register("reed_desk", () -> new ReedDesk(
            BlockBehaviour.Properties.of().strength(-1, 3600000).pushReaction(PushReaction.BLOCK)
            .noOcclusion().sound(SoundType.WOOD).lightLevel(bs -> switch (bs.getValue(ReedDesk.FORM)) {
                case 1, 2 -> 9;
                case 3, 6 -> 13;
                case 4, 8 -> 8;
                default -> 2;
            })));
    static final DeferredBlock<Block> STRIP = BLOCKS.register("reed_border", () ->
            new Block(BlockBehaviour.Properties.of().strength(2).sound(SoundType.WOOD)));
    static final DeferredBlock<Block> EYE = BLOCKS.register("reed_eye", () ->
            new Block(BlockBehaviour.Properties.of().strength(2).sound(SoundType.WOOD).lightLevel(bs -> 8)));
    static final DeferredBlock<Block> LIT = BLOCKS.register("reed_sun", () ->
            new Block(BlockBehaviour.Properties.of().strength(2).sound(SoundType.WOOD).lightLevel(bs -> 15)));
    private static final DeferredItem<Item> CUP = ITEMS.registerSimpleItem("reed_cup", new Item.Properties().stacksTo(1));
    private static final DeferredItem<Item> PRINT = ITEMS.registerSimpleItem("reed_print", new Item.Properties().stacksTo(1));

    public static void register(IEventBus bus) {
        for (var name : new String[]{"wake", "strike", "rest", "dog", "hollow", "line", "clink", "answer"}) {
            var id = ResourceLocation.fromNamespaceAndPath(NS, "reed." + name);
            SOUNDS.put(name, VOICES.register(id.getPath(), () -> SoundEvent.createVariableRangeEvent(id)));
        }
        VOICES.register(bus);
        BLOCKS.register(bus);
        ITEMS.register(bus);
        ReedBeast.register(bus);
        NeoForge.EVENT_BUS.addListener(ReedSite::commands);
    }

    /** Administration places a complete landscape once. The expedition itself needs no commands. */
    private static void commands(RegisterCommandsEvent event) {
        event.getDispatcher().register(Commands.literal("reedbank").requires(s -> s.hasPermission(2))
                .executes(c -> ReedBank.place(c.getSource().getPlayerOrException())));
    }

    public static void voice(ServerLevel level, BlockPos pos, String sound, float volume, float pitch) {
        level.playSound(null, pos, SOUNDS.get(sound).get(), SoundSource.BLOCKS, volume, pitch);
    }

    @Nullable
    public static Dog partner(ServerPlayer owner) {
        var tag = owner.getPersistentData().getCompound(Player.PERSISTED_NBT_TAG);
        String key = "pineapple_workstation:companion";
        if (!tag.hasUUID(key) || !(owner.serverLevel().getEntity(tag.getUUID(key)) instanceof Dog dog)) return null;
        return dog.getTags().contains("pineapple_companion") && dog.isOwnedBy(owner)
                && dog.isAlive() && !dog.isDefeated() && !dog.isOrderedToSit() && !dog.isLeashed()
                && dog.getTarget() == null && owner.distanceToSqr(dog) <= 36 ? dog : null;
    }

    private static final int WAITING = 0, AWAY = 1, TOGETHER = 2, SOLD = 3, LOST = 4;
    private static final class Record {
        int state;
        boolean paid;
        Record(int state, boolean paid) { this.state = state; this.paid = paid; }
    }
    private final Map<BlockPos, Record> sites = new HashMap<>();
    private static final Factory<ReedSite> FACTORY = new Factory<>(ReedSite::new, ReedSite::load);
    private static ReedSite data(ServerLevel level) {
        return level.getDataStorage().computeIfAbsent(FACTORY, "pineapple_reed_bank");
    }
    private static ReedSite load(CompoundTag tag, HolderLookup.Provider context) {
        var result = new ReedSite();
        var list = tag.getList("Sites", Tag.TAG_COMPOUND);
        for (int i = 0; i < list.size(); i++) {
            CompoundTag entry = list.getCompound(i);
            result.sites.put(BlockPos.of(entry.getLong("Origin")),
                    new Record(entry.getInt("State"), entry.getBoolean("Paid")));
        }
        return result;
    }
    @Override public CompoundTag save(CompoundTag tag, HolderLookup.Provider context) {
        var list = new ListTag();
        sites.forEach((pos, record) -> {
            var entry = new CompoundTag();
            entry.putLong("Origin", pos.asLong());
            entry.putInt("State", record.state);
            entry.putBoolean("Paid", record.paid);
            list.add(entry);
        });
        tag.put("Sites", list);
        tag.putInt("Layout", 1);
        return tag;
    }
    static void add(ServerLevel level, BlockPos origin) {
        var db = data(level);
        db.sites.put(origin.immutable(), new Record(WAITING, false));
        db.setDirty();
    }
    public static int mode(ServerLevel level, BlockPos origin) {
        var site = data(level).sites.get(origin);
        return site == null ? TOGETHER : site.state;
    }

    private static ItemStack keepsake(ServerLevel level, BlockPos o, boolean cup) {
        var stack = new ItemStack(cup ? CUP.get() : PRINT.get());
        var id = new CompoundTag();
        id.putLong("Origin", o.asLong());
        id.putString("Dimension", level.dimension().location().toString());
        stack.set(DataComponents.CUSTOM_DATA, CustomData.of(id));
        stack.set(DataComponents.LORE, new ItemLore(java.util.List.of(
                Component.literal(cup ? "一耳缺金。西厢有道一模一样的缺口。" : "两只鸟的尾巴，合成了一条游鱼。"),
                Component.literal(cup ? "公话亭收单只，原案可放回。" : "芦汊汛线 · 九六年秋 · 双杯合拓"))));
        return stack;
    }

    private static boolean matches(ItemStack stack, ServerLevel level, BlockPos origin) {
        if (!stack.is(CUP.get())) return false;
        var tag = stack.getOrDefault(DataComponents.CUSTOM_DATA, CustomData.EMPTY).copyTag();
        return tag.contains("Origin", Tag.TAG_LONG) && tag.getLong("Origin") == origin.asLong()
                && tag.getString("Dimension").equals(level.dimension().location().toString());
    }

    static BlockState desk(int form) {
        return DESK.get().defaultBlockState().setValue(ReedDesk.FORM, form);
    }

    private static void refresh(ServerLevel level, BlockPos o, Record record) {
        setDesk(level, o.offset(TABLE), record.state == WAITING ? 1 : 0);
        setDesk(level, o.offset(PAIR), record.state == TOGETHER ? 3 : 2);
        var handset = o.offset(PHONE);
        if (!level.getBlockState(handset).is(DESK.get())) handset = handset.below();
        setDesk(level, handset, switch (record.state) {
            case TOGETHER -> record.paid ? 8 : 6;
            case SOLD -> 5;
            case LOST -> 7;
            default -> 4;
        });
        if (record.state == TOGETHER) {
            // Never overwrite work the player has done. Relight only surviving, specific medallions.
            for (int x : new int[]{-3, 3}) for (int z : new int[]{24, 27, 31, 35, 39}) {
                var p = o.offset(x, 0, z);
                if (level.getBlockState(p).is(EYE.get())) level.setBlockAndUpdate(p, LIT.get().defaultBlockState());
            }
        }
        data(level).setDirty();
    }
    private static void setDesk(ServerLevel level, BlockPos pos, int form) {
        if (level.getBlockState(pos).is(DESK.get())) level.setBlockAndUpdate(pos, desk(form));
    }

    static void touch(ServerPlayer player, BlockPos pos, int form) {
        var level = player.serverLevel();
        if (!player.canInteractWithBlock(pos, 0) || player.isSpectator()) return;
        var sight = player.pick(player.blockInteractionRange() + 0.25, 1, false);
        if (!(sight instanceof BlockHitResult hit) || hit.getType() != HitResult.Type.BLOCK
                || !hit.getBlockPos().equals(pos)) return;
        var socket = form < 2 ? TABLE : form < 4 ? PAIR : PHONE;
        var origin = pos.subtract(socket);
        // A first-run bank has its telephone on the floor. Never move an old saved fixture.
        if (socket == PHONE && !data(level).sites.containsKey(origin)
                && data(level).sites.containsKey(origin.above())) origin = origin.above();
        var record = data(level).sites.get(origin);
        if (record == null) return;
        var stack = player.getMainHandItem();
        boolean has = matches(stack, level, origin);
        boolean room = player.getInventory().getFreeSlot() != -1;
        if (stack.is(CUP.get()) && !has) {
            say(player, "杯底的汛线桩号不对。这不是这一处的杯。");
            return;
        }
        if (socket == PHONE) {
            voice(level, pos, "line", 0.82f, 1);
            if (record.state == AWAY && has) {
                stack.shrink(1);
                record.state = SOLD;
                record.paid = true;
                refresh(level, origin, record);
                player.getInventory().placeItemBackInInventory(new ItemStack(Items.EMERALD, 8));
                say(player, "八颗绿宝石落进找零盒。收货人剪断电话线，堤下又响了一声。");
                voice(level, pos, "clink", 0.64f, 0.87f);
            } else if (record.state == TOGETHER && !record.paid) {
                if (!room) { say(player, "给合拓留一格空背包，再接听。"); return; }
                if (!player.addItem(keepsake(level, origin, false))) return;
                record.paid = true;
                refresh(level, origin, record);
                say(player, "守线员把合拓留给了你。漆鸟相对，尾下竟藏着一条鱼。");
                voice(level, pos, "answer", 0.75f, 1);
            } else if (record.state == AWAY && player.isShiftKeyDown() && stack.isEmpty()) {
                BlockPos checked = origin;
                if (player.getInventory().contains(s -> matches(s, level, checked))) {
                    say(player, "漆杯还在身上。拿在主手交货，或送回去。"); return;
                }
                long now = level.getGameTime();
                var t = player.getPersistentData();
                if (t.getLong("reed_missing") == origin.asLong() && t.getLong("reed_confirm") > now
                        && t.getLong("reed_confirm") - now < 180) {
                    record.state = LOST;
                    refresh(level, origin, record);
                    say(player, "挂失已登记。这张收货单作废了。堤下仍缺一只耳朵。");
                } else {
                    t.putLong("reed_missing", origin.asLong());
                    t.putLong("reed_confirm", now + 200);
                    say(player, "挂失会永久作废这单。等一秒，十秒内再次空手潜行接听确认。");
                }
            } else {
                switch (record.state) {
                    case SOLD -> say(player, "断线。找零盒里只剩一小块金漆。");
                    case TOGETHER -> say(player, "守线员说，今夜从堤上传来的只有蛙声。合拓已取。");
                    case LOST -> say(player, "芦汊汛线存根 · 一只漆耳杯下落不明。");
                    case AWAY -> say(player, "手持漆耳杯交货。若遗失，空手潜行接听挂失。");
                    default -> {
                        say(player, "守线员小樊 · 九六年大水冲开了楚椁。收货人出八颗绿宝石，叫我只找一只耳杯。");
                        say(player, "西厢好像还有一只。要是能配成对，我替你留张拓片。杯一响，狗只能哄它一瞬。");
                    }
                }
            }
        } else if (socket == TABLE && record.state == WAITING) {
            if (!room) { say(player, "先空出一格行囊。"); return; }
            if (!player.addItem(keepsake(level, origin, true))) return;
            record.state = AWAY;
            refresh(level, origin, record);
            feedback(level, pos, "clink");
            say(player, "当心背后！主手持杯可放回。走青灯去西厢配对，或去公话亭交货。");
        } else if (record.state == AWAY && has) {
            stack.shrink(1);
            record.state = socket == PAIR ? TOGETHER : WAITING;
            refresh(level, origin, record);
            feedback(level, pos, record.state == TOGETHER ? "answer" : "clink");
            say(player, record.state == TOGETHER ? "两耳相扣。兽伏下了。去公话亭接小樊的回电。"
                    : "杯底落回旧痕。木兽的呼吸放缓了。");
        } else if (record.state == TOGETHER) {
            say(player, "补好了。灯纹从这里一直亮到来路。");
        } else if (record.state == SOLD || record.state == LOST) {
            say(player, "空下来的那半边，落满了灰。");
        } else {
            say(player, record.state == AWAY ? "主手持汛线漆耳杯，轻触案面。"
                    : "漆案的右半边少了一只耳杯。角后的长棺前，也有这样的鸟纹。");
        }
    }

    private static void feedback(ServerLevel level, BlockPos pos, String sound) {
        voice(level, pos, sound, 0.92f, 1);
        level.sendParticles(ParticleTypes.WAX_ON, pos.getX()+0.5, pos.getY()+0.84, pos.getZ()+0.5,
                10, 0.19, 0.13, 0.19, 0.04);
    }
    private static void say(ServerPlayer target, String words) {
        target.sendSystemMessage(Component.literal("芦汊  ").withStyle(ChatFormatting.GOLD)
                .append(Component.literal(words).withStyle(ChatFormatting.WHITE)));
    }
}
