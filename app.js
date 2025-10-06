async function getAndShowCupcakes() {
const res = await axios.get('/api/cupcakes');
const cupcakes = res.data.cupcakes;
const $list = $('#cupcakes-list');
$list.empty();


for (let c of cupcakes) {
const $li = $(`
<li data-id="${c.id}">
<img src="${c.image}" alt="${c.flavor}" width="100" />
<b>${c.flavor}</b> — ${c.size} — ${c.rating}
<button class="delete">Delete</button>
</li>
`);
$li.find('.delete').on('click', async () => {
await axios.delete(`/api/cupcakes/${c.id}`);
getAndShowCupcakes();
});
$list.append($li);
}
}


$(async function() {
await getAndShowCupcakes();


$('#new-cupcake-form').on('submit', async function(e) {
e.preventDefault();
const data = {
flavor: $(this).find('[name=flavor]').val(),
size: $(this).find('[name=size]').val(),
rating: $(this).find('[name=rating]').val(),
image: $(this).find('[name=image]').val() || undefined
};


await axios.post('/api/cupcakes', data);
this.reset();
await getAndShowCupcakes();
});
});