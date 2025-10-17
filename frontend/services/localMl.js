export function scoreText(text){
  if(!text) return 0.5
  if(text.includes('قلق')||text.includes('خوف')) return 0.85
  if(text.includes('سعادة')||text.includes('فرح')) return 0.2
  return 0.5
}