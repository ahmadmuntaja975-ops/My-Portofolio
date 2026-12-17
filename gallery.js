(() => {
  const find = id => document.getElementById(id)
  const cards = [...document.querySelectorAll('#library .entry')]
  const search = find('find-project')
  const category = find('category')
  const more = find('more-items')
  let limit = 8

  function show() {
    const tokens = search.value.trim().toLowerCase().split(/\s+/)
    let total = 0
    for (const card of cards) {
      const matches = (!category.value || card.dataset.group === category.value)
        && tokens.every(word => card.dataset.search.includes(word))
      card.hidden = !matches || ++total > limit
    }
    find('matches').textContent = total
      ? 'Showing ' + Math.min(total,limit) + ' of ' + total + ' projects'
      : 'No matches. Try another keyword or clear the filters.'
    more.hidden = total <= limit
    more.textContent = 'Show ' + Math.min(8,Math.max(0,total-limit)) + ' more'
  }
  function reset() {
    limit = 8
    show()
  }
  function openLinkedProject() {
    const target = find(location.hash.slice(1))
    if (!target?.classList.contains('entry')) return
    category.value = ''
    search.value = target.id.slice(5)
    reset()
    target.scrollIntoView({block:'start'})
  }
  search.addEventListener('input',reset)
  category.addEventListener('change',reset)
  find('clear-projects').onclick = () => {
    search.value = category.value = ''
    history.replaceState(null,'','#projects')
    reset()
    search.focus()
  }
  more.onclick = () => {
    limit += 8
    show()
  }
  window.addEventListener('hashchange',openLinkedProject)
  show()
  openLinkedProject()
})()
