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

## Editing the menu

Add or change an entry in the `dishes` array:

    {id:9, name:'Dish name', desc:'One line', image:'dish-photo.jpg'}

Keep `id` unique. Drop the photo in this folder and point `image` at it.

## Deploy

Push to `main`. `.github/workflows/deploy.yml` publishes to GitHub Pages.
