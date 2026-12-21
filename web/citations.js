// A reference points to a document. Each mention keeps its own page and quote.
export function references(result) {
  const sources = new Map(result.sources.map((hit) => [hit.id, hit]))
  const papers = new Map()
  const mentions = []
  for (const claim of result.claims) {
    const hit = sources.get(claim.source)
    if (!hit) throw new Error('В ответе нет текста источника. Повтори вопрос.')
    if (!papers.has(hit.doc)) {
      papers.set(hit.doc, { number: papers.size + 1, hit, mentions: [] })
    }
    const paper = papers.get(hit.doc)
    const mention = { number: paper.number, hit, claim }
    paper.mentions.push(mention)
    mentions.push(mention)
  }
  return { papers: Array.from(papers.values()), mentions }
}

export function locationLabel(hit) {
  return hit.page ? 'с. ' + hit.page : 'фр. ' + hit.n
}

export function plain(result) {
  const { papers, mentions } = references(result)
  const lines = [result.previous, result.question, '']
  if (result.limitation) lines.push(result.limitation, '')
  if (!mentions.length) lines.push(result.notice)
  for (const { claim, hit, number } of mentions) {
    lines.push(claim.text + ' [' + number + ', ' + locationLabel(hit) + ']', '')
  }
  for (const { number, hit } of papers) {
    const title = hit.arxiv ? hit.title : hit.filename
    lines.push('[' + number + '] ' + title + (hit.url ? ' ' + hit.url : ''))
  }
  return lines
    .filter((line) => line != null)
    .join('\n')
    .trim()
}
