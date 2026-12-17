package com.valoyobiki;

import com.simibubi.create.content.processing.sequenced.SequencedAssemblyItem;
import net.minecraft.world.item.Item;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

public final class ModItems {
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(Valoyobiki.MODID);

    /** The one real item of the mod. */
    public static final DeferredItem<Item> VALOYOBIKI =
            ITEMS.registerSimpleItem("valoyobiki", new Item.Properties());

    /**
     * Transitional item required by Create's Sequenced Assembly: it is what travels along the belt
     * between the press / deployer steps. It is not craftable and not in any creative tab; players only
     * ever see it as the half-finished item on the assembly line.
     */
    public static final DeferredItem<SequencedAssemblyItem> INCOMPLETE_VALOYOBIKI =
            ITEMS.registerItem("incomplete_valoyobiki", SequencedAssemblyItem::new);

    private ModItems() {}
}
