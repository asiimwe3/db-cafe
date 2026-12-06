# DB Café, Kyenjojo

Menu, ordering and WhatsApp checkout for DB Café in Kyenjojo Town, Uganda.

Live: https://asiimwe3.github.io/db-cafe/

## How it works

One page, no build step. The menu is a `dishes` array in `index.html`; each dish
carries its own photo from this folder. The basket and the order form hand off to
WhatsApp on +256 762 306 675 with the order written out, so the kitchen sees it
exactly as the customer typed it.

Prices are shown as "on request" because the kitchen confirms today's price and
availability on WhatsApp before anything is paid.

## The menu

22 dishes in three groups, filtered by the chips above the grid:

- Ugandan local: matooke and beef in groundnut sauce, posho and beans, luwombo,
  beef stew and rice, goat stew, malakwang, sweet potatoes, cassava and beans,
  grilled chicken and rice, smoked tilapia
- Fast food: rolex, kikomando, burger, club sandwich, loaded fries, samosas, mandazi
- Drinks: mango juice, passion fruit juice, bushera, tea, iced coffee

Add or change an entry in the `dishes` array:

    {id:23, name:'Dish name', cat:'local', desc:'One line', image:'dish-photo.webp'}

`cat` is one of `local`, `fast`, `drinks`. Keep `id` unique. Drop the photo in
this folder and point `image` at it.

## Delivery

The Delivery section embeds an OpenStreetMap view of Kyenjojo Town and lists the
areas served: town centre and market, Kasiina, District Headquarters side, Link
Bus Park and the highway, Kirongo, Kyamutasa, Ntoma. The order form offers the
same areas as chips. Google refuses to be framed, so its directions link opens in
a new tab instead of an iframe.

Delivery fees are confirmed on WhatsApp rather than printed, because they depend
on distance and order size.

## Deploy

Push to `main`. `.github/workflows/deploy.yml` publishes to GitHub Pages.
