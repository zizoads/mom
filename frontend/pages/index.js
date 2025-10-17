import Link from 'next/link'
import MoodWidget from '../components/MoodWidget'

export default function Home(){
  return (
    <div style={{maxWidth:900, margin:'20px auto', padding:20}}>
      <h1>Harmoniya — الانسجام الأسري للحمل</h1>
      <MoodWidget />
      <div style={{marginTop:20}}>
        <Link href="/fetal/20"><a>شاشة تطور الجنين (أسبوع 20)</a></Link><br/>
        <Link href="/upload_belly"><a>التقاط صورة بطن</a></Link><br/>
        <Link href="/chat"><a>دردشة عائلية</a></Link><br/>
        <Link href="/family"><a>لوحة الأسرة</a></Link>
      </div>
    </div>
  )
}