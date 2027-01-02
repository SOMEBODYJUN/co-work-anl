package com.pineapple.workstation.reed;

import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** The four lacquer tray states and the five exchange states share a single footprint. */
final class ReedDesk extends Block {
    static final IntegerProperty FORM = IntegerProperty.create("form", 0, 8);
    private static final VoxelShape TABLE = box(0,0,1,16,9,15);
    private static final VoxelShape SINGLE = Shapes.or(TABLE, box(1,9,4,15,13,12));
    private static final VoxelShape SWITCH = Shapes.or(box(1,0,2,15,6,15), box(2,6,6,14,13,15));
    ReedDesk(Properties props) { super(props); }
    @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> def) {
        def.add(FORM);
    }
    @Override protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext collision) {
        return switch (state.getValue(FORM)) {
            case 0 -> TABLE;
            case 1, 2, 3 -> SINGLE;
            default -> SWITCH;
        };
    }
    @Override protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player,
                                                         BlockHitResult hit) {
        if (player instanceof ServerPlayer owner) ReedSite.touch(owner, pos, state.getValue(FORM));
        return InteractionResult.sidedSuccess(level.isClientSide);
    }
}
