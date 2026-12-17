package com.valoyobiki;

import net.minecraft.world.item.CreativeModeTabs;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.event.BuildCreativeModeTabContentsEvent;

/** Common (client + server) entry point. */
@Mod(Valoyobiki.MODID)
public class Valoyobiki {
    public static final String MODID = "valoyobiki";

    public Valoyobiki(IEventBus modEventBus) {
        ModItems.ITEMS.register(modEventBus);
        modEventBus.addListener(Valoyobiki::addCreativeTabItems);
    }

    private static void addCreativeTabItems(BuildCreativeModeTabContentsEvent event) {
        // Only the finished item is shown to players. The in-progress item exists purely
        // for Create's Sequenced Assembly and is intentionally not listed anywhere.
        if (event.getTabKey() == CreativeModeTabs.TOOLS_AND_UTILITIES) {
            event.accept(ModItems.VALOYOBIKI);
        }
    }
}
