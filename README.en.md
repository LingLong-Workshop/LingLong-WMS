![LingLong WMS · Every part in its place. One HTML file. One Excel workbook.](.github/assets/hero-en.webp)

<p align="center"><img src=".github/assets/features.svg" width="536" alt="HTML under 1 MB · Up to 6 levels · 50,000 slots per workbook · Works offline"></p>

<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<p align="center"><strong><a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest">Latest release</a></strong> · <a href="https://linglong-workshop.github.io/LingLong-WMS/">Live demo</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-WMS.html">Download HTML</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-WMS.zip">Full package</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-Template.xlsx">Workbook template</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-Delta.xlsx">Delta template</a></p>

# LingLong WMS

A friend (小新) gave me a parts organizer that cost just a few yuan. It came with a sheet of blank labels.

Fitting “100Ω, 0603, ±1%” on a tiny label was a squeeze. Every time I moved a part, I’d have to print another one. **What if I just numbered the slots and let Excel keep track of what was inside?**

That’s how LingLong started.

<p align="center">
  <img src=".github/assets/first-parts-box.webp" width="600" alt="The original blue parts organizer with a sheet of blank labels on top"><br>
  <em>I built a warehouse management system so I wouldn’t have to keep rewriting labels.</em>
</p>

## Try it with the demo

Open the standalone HTML file in a browser. On first launch, choose **Reset demo** and open **Inventory**. Search for `100Ω 0603` and select the highlighted slot to see its location and stock count.

## From one parts box to several warehouses

Start with the rows and columns of a single box. Add levels as you acquire more bins, racks, or storage space.

| Your space | Location hierarchy |
| --- | --- |
| One parts box | Row → Column |
| Several organizers | Container → Row → Column |
| Workshop | Rack → Container → Row → Column |
| Warehouse with zones | Zone → Rack → Container → Row → Column |
| Multiple warehouses | Warehouse → Zone → Rack → Container → Row → Column |

Rename any of the first four levels. At home, “Room → Drawer” might make more sense than “Rack → Container.” The last two levels stay fixed as row and column, with a separate grid size for each container.

## Everyday tasks

- **Find a part.** The map mirrors your physical layout. Switch between a compact overview and detailed specs. Collapse one container or all of them.
- **Label and scan.** Print Code 128 barcodes, QR codes, or plain IDs for selected slots or a whole container on a label printer or A4 paper. Enter locations by hand or scan continuously to receive or issue stock.
- **Plan purchases.** Set alerts by quantity or percentage of target stock and export a shopping list. Reserve slots for depleted items or filter and release them in bulk.
- **Trace changes.** Enable transaction logging to track receipts, issues, transfers, adjustments, and bulk deletions. Export or archive the log as needed.

## Your inventory travels in one Excel workbook

Each category gets its own worksheet. Track resistance, package, and tolerance for resistors, or style, color, and size for clothing. For bulk changes, download a template, fill in ADD, UPDATE, DELETE, IN, or OUT, and review the batch before applying it.

To switch computers, export the full workbook and open it in LingLong. Your layout, stock, preferences, and recorded transactions travel together.

> Your browser saves a local draft. It does not update the original workbook. In temporary mode, export and check your download before refreshing or closing the page.

## We hope you outgrow LingLong someday

Maybe you started with a single parts box, just like we did. We hope LingLong helps you set up your first workshop, fill your first warehouse, and grow to the point where you need a larger ERP system.

When that day comes, the Excel workbook you already have gives you a head start. It’s unencrypted, and you can read and edit it without LingLong. You don’t need to ask us for your data or pay to get it back.

Your current stock can become your opening balances. Check how the new system maps fields and whether it accepts historical transactions. Keep the original workbook and any archived logs so you can always trace what changed.

**We want you to stay because LingLong works for you. When you’re ready to move on, we want leaving to be as easy as getting started.**

## Bring your own AI

Settings includes three prompts you can copy into an AI tool of your choice. Plan a grid from a photo of an organizer, turn label photos into an import sheet, or migrate an old spreadsheet. Review the result before importing it. Everyday inventory tasks work without AI.

## Development and contributions

[Build and contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Source](src/)

The standalone app runs without a build step, a server, or an account. The [web app](https://linglong-workshop.github.io/LingLong-WMS/) supports installation. Export your workbook before switching between versions or devices.

[Open an issue](https://github.com/LingLong-Workshop/LingLong-WMS/issues) with your browser version, steps to reproduce, and what you expected to happen. Use sample data in screenshots and workbooks.

## License and thanks

LingLong WMS is available under **[GPL-3.0-only](LICENSE)** or a separate **[commercial license](COMMERCIAL.md)**.

Individuals and businesses can use LingLong under GPLv3, including for commercial purposes. When distributing it, follow the GPLv3 terms for licensing, notices and corresponding source. Contact us for separate terms if you need to ship LingLong as part of a proprietary product.

Thanks to the friend (小新) who gave me that first parts organizer, and to the [authors of pako, sax-js, JsBarcode, Lucide and other open-source projects](THIRD-PARTY-NOTICES.md). Their work helps one small HTML file handle Excel workbooks, print labels and run offline.

---

<p align="center"><strong>Built with curiosity, powered by AI.</strong><br>
It started with a little parts box. For everyone who loves to tinker.<br>
Designed by 玲珑工坊 · Made in Shenzhen</p>
