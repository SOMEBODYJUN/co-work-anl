package com.pineapple.workstation.client;

import com.pineapple.workstation.PineappleWorkstation;
import doggytalents.api.events.RegisterDogSkinJsonPathEvent;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;

/** Add one namespaced skin through DTN's extension point, leaving the stock catalogue intact. */
@EventBusSubscriber(modid = PineappleWorkstation.ID, value = Dist.CLIENT)
public final class PineappleSkin {
    private PineappleSkin() {}

    @SubscribeEvent
    public static void register(RegisterDogSkinJsonPathEvent event) {
        event.register(ResourceLocation.fromNamespaceAndPath(
                PineappleWorkstation.ID, "textures/entity/dog/skin.json"));
    }
}
