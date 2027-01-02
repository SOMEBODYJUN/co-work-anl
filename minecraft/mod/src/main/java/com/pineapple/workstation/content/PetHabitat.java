package com.pineapple.workstation.content;

import com.pineapple.workstation.PineappleWorkstation;
import net.minecraft.world.item.Item;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

public final class PetHabitat {
    private static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(PineappleWorkstation.ID);
    public static final DeferredItem<DogHouseKitItem> DOG_HOUSE_KIT = ITEMS.registerItem(
            "dog_house_kit", DogHouseKitItem::new, new Item.Properties().stacksTo(1));

    private PetHabitat() {}

    public static void register(IEventBus modBus) {
        ITEMS.register(modBus);
    }
}
