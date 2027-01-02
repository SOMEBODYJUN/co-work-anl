package com.pineapple.workstation.content;

import doggytalents.DoggyBlocks;
import doggytalents.common.block.FoodBowlBlock;
import doggytalents.common.util.DogBedUtil;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.LanternBlock;
import net.minecraft.world.level.block.RotatedPillarBlock;
import net.minecraft.world.level.block.StairBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;

/** Builds a real, dismantlable kennel. The click marks the centre of the porch. */
public final class DogHouseKitItem extends Item {
    public DogHouseKitItem(Properties properties) {
        super(properties);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext context, List<Component> lines, TooltipFlag flag) {
        lines.add(Component.translatable(getDescriptionId() + ".hint").withStyle(ChatFormatting.GOLD));
    }

    @Override
    public InteractionResult useOn(UseOnContext context) {
        var player = context.getPlayer();
        if (player == null || context.getClickedFace() != Direction.UP) return InteractionResult.PASS;
        if (!(context.getLevel() instanceof ServerLevel level)) return InteractionResult.SUCCESS;

        var kit = context.getItemInHand();
        var house = new Kennel(context.getClickedPos().above(), player.getDirection());
        if (!house.fits(level, player, kit) || !house.build(level, player)) {
            player.displayClientMessage(Component.translatable(getDescriptionId() + ".blocked"), true);
            return InteractionResult.FAIL;
        }
        kit.consume(1, player);
        level.playSound(null, house.door(), SoundEvents.WOOD_PLACE, SoundSource.BLOCKS, 1f, 0.9f);
        player.displayClientMessage(Component.translatable(getDescriptionId() + ".built"), true);
        return InteractionResult.CONSUME;
    }

    private record Kennel(BlockPos door, Direction inward) {
        private BlockPos at(int x, int y, int z) {
            return door.relative(inward.getClockWise(), x).relative(inward, z).above(y);
        }

        private boolean fits(ServerLevel level, Player player, ItemStack kit) {
            // Check the whole footprint, including the spaces that will remain empty.
            for (int x = -2; x <= 2; x++) {
                for (int z = 0; z <= 4; z++) {
                    BlockPos floor = at(x, -1, z);
                    if (!level.isLoaded(floor) || !level.isInWorldBounds(floor)
                            || !level.getBlockState(floor).isFaceSturdy(level, floor, Direction.UP)
                            || !level.getFluidState(floor).isEmpty() || level.getBlockEntity(floor) != null) {
                        return false;
                    }
                    for (int y = 0; y < 4; y++) {
                        BlockPos pos = at(x, y, z);
                        if (!level.isInWorldBounds(pos) || !level.getWorldBorder().isWithinBounds(pos)
                                || !level.mayInteract(player, pos) || !player.mayUseItemAt(pos, Direction.UP, kit)
                                || !level.isEmptyBlock(pos) || level.getBlockEntity(pos) != null) {
                            return false;
                        }
                    }
                }
            }
            AABB volume = new AABB(at(-2, 0, 0)).minmax(new AABB(at(2, 3, 4)));
            return level.getEntities(null, volume).isEmpty();
        }

        private Map<BlockPos, BlockState> blueprint() {
            Map<BlockPos, BlockState> plan = new LinkedHashMap<>();
            var post = Blocks.STRIPPED_SPRUCE_LOG.defaultBlockState();
            var board = Blocks.OAK_PLANKS.defaultBlockState();
            var rail = Blocks.SPRUCE_FENCE.defaultBlockState();
            var roof = Blocks.DARK_OAK_STAIRS.defaultBlockState();
            var ridge = Blocks.DARK_OAK_LOG.defaultBlockState().setValue(RotatedPillarBlock.AXIS, inward.getAxis());
            var crossbeam = post.setValue(RotatedPillarBlock.AXIS, inward.getClockWise().getAxis());

            // Two open side windows and a three-wide, two-high entrance for a leashed dog.
            for (int side : new int[] {-1, 1}) {
                for (int z = 1; z <= 4; z++) {
                    boolean corner = z == 1 || z == 4;
                    plan.put(at(side * 2, 0, z), corner ? post : board);
                    plan.put(at(side * 2, 1, z), corner ? post : rail);
                }
                var slope = roof.setValue(StairBlock.FACING,
                        side < 0 ? inward.getClockWise() : inward.getCounterClockWise());
                for (int z = 0; z <= 4; z++) {
                    plan.put(at(side * 2, 2, z), slope);
                    plan.put(at(side, 3, z), slope);
                }
            }
            for (int x = -1; x <= 1; x++) {
                plan.put(at(x, 0, 4), board);
                plan.put(at(x, 1, 4), x == 0 ? rail : board);
                plan.put(at(x, 2, 4), crossbeam);
                plan.put(at(x, 2, 1), crossbeam);
            }
            for (int z = 0; z <= 4; z++) plan.put(at(0, 3, z), ridge);
            plan.put(at(0, 2, 0), Blocks.LANTERN.defaultBlockState().setValue(LanternBlock.HANGING, true));
            plan.put(at(-2, 0, 0), rail);
            for (int x = -1; x <= 1; x++) {
                plan.put(at(x, 0, 3), Blocks.ORANGE_CARPET.defaultBlockState());
                if (x != 0) plan.put(at(x, 0, 2), Blocks.ORANGE_CARPET.defaultBlockState());
            }
            plan.put(at(0, 0, 2), DoggyBlocks.DOG_BED.get().defaultBlockState());
            // The normal placement hook derives this from the fluid at the site. The kit requires dry ground.
            plan.put(at(2, 0, 0), DoggyBlocks.FOOD_BOWL.get().defaultBlockState()
                    .setValue(FoodBowlBlock.WATERLOGGED, false));
            return plan;
        }

        private boolean build(ServerLevel level, Player player) {
            var plan = blueprint();
            Map<BlockPos, BlockState> before = new LinkedHashMap<>();
            boolean complete = false;
            try {
                for (var entry : plan.entrySet()) {
                    var pos = entry.getKey();
                    var state = Block.updateFromNeighbourShapes(entry.getValue(), level, pos);
                    var prior = level.getBlockState(pos);
                    if (!prior.isAir() || state.isAir() || !state.canSurvive(level, pos)) return false;
                    before.put(pos, prior);
                    if (!level.setBlock(pos, state, Block.UPDATE_ALL)) return false;
                }
                // The DTN placement hooks initialise the placer, facing, casing and bedding.
                placeContents(level, player, at(0, 0, 2),
                        DogBedUtil.createItemStackForced(Blocks.SPRUCE_PLANKS, Blocks.ORANGE_WOOL));
                placeContents(level, player, at(2, 0, 0), new ItemStack(DoggyBlocks.FOOD_BOWL.get()));
                complete = true;
                return true;
            } finally {
                if (!complete) {
                    for (var pos : List.copyOf(before.keySet()).reversed()) {
                        if (level.getBlockState(pos).is(plan.get(pos).getBlock())) {
                            level.setBlock(pos, before.get(pos), Block.UPDATE_ALL | Block.UPDATE_SUPPRESS_DROPS);
                        }
                    }
                }
            }
        }

        private static void placeContents(ServerLevel level, Player player, BlockPos pos, ItemStack stack) {
            var state = level.getBlockState(pos);
            state.getBlock().setPlacedBy(level, pos, state, player, stack);
            level.sendBlockUpdated(pos, state, level.getBlockState(pos), Block.UPDATE_CLIENTS);
        }
    }
}
