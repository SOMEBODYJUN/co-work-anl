package com.pineapple.workstation.gameplay;

import com.pineapple.workstation.PineappleWorkstation;
import java.util.List;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.event.entity.player.PlayerInteractEvent;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

/** A separate control so switching DTN's own whistle mode never disables ceasefire. */
public final class CommandWhistle extends Item {
    private static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(PineappleWorkstation.ID);
    public static final DeferredItem<CommandWhistle> WHISTLE =
            ITEMS.registerItem("command_whistle", CommandWhistle::new, new Properties().stacksTo(1));

    private CommandWhistle(Properties properties) {
        super(properties);
    }

    public static void register(IEventBus bus) {
        ITEMS.register(bus);
        // Intercept before the villager trade screen, the dog's sit toggle or a
        // container handles a close-range click. Cancel identically on both sides.
        NeoForge.EVENT_BUS.addListener(CommandWhistle::onEntity);
        NeoForge.EVENT_BUS.addListener(CommandWhistle::onBlock);
    }

    private static void onEntity(PlayerInteractEvent.EntityInteractSpecific event) {
        if (!(event.getItemStack().getItem() instanceof CommandWhistle)) return;
        event.setCanceled(true);
        event.setCancellationResult(InteractionResult.sidedSuccess(event.getLevel().isClientSide));
        if (event.getEntity() instanceof ServerPlayer player) PineappleDog.whistle(player);
    }

    private static void onBlock(PlayerInteractEvent.RightClickBlock event) {
        if (!(event.getItemStack().getItem() instanceof CommandWhistle)) return;
        event.setCanceled(true);
        event.setCancellationResult(InteractionResult.sidedSuccess(event.getLevel().isClientSide));
        if (event.getEntity() instanceof ServerPlayer player) PineappleDog.whistle(player);
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player user, InteractionHand hand) {
        if (user instanceof ServerPlayer player) PineappleDog.whistle(player);
        return InteractionResultHolder.sidedSuccess(user.getItemInHand(hand), level.isClientSide);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> lines, TooltipFlag flag) {
        lines.add(Component.literal("右键指定目标 · 潜行右键立即停战").withStyle(ChatFormatting.GOLD));
        lines.add(Component.literal("对空右键打开口令菜单，按 T 点击指令").withStyle(ChatFormatting.GRAY));
    }
}
