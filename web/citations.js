// Preserve every referenced paper for "which of these ...?" follow-ups.
export function followUpTerms(result) {
  if (result.mode === 'overview') {
    const names = result.claims.map((c) => result.sources.find((h) => h.id === c.source)?.short)
    return Array.from(new Set(names.filter(Boolean)))
      .join('\n')
      .slice(0, 540)
  }
  return result.claims
    .filter((c) => ['choice', 'alternative', 'fact'].includes(c.role))
    .map((c) => c.text)
    .join(' ')
    .slice(0, 540)
}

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

// Python offsets count Unicode code points. String.slice would count a surrogate pair twice.
export function quoteParts(text, { start, end }) {
  const chars = Array.from(text)
  return [chars.slice(0, start).join(''), chars.slice(start, end).join(''), chars.slice(end).join('')]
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
