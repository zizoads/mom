import React, {useRef, useEffect} from 'react'
import * as THREE from 'three'

export default function Fetal3D({mood='neutral'}){
  const mountRef = useRef(null)

  useEffect(()=>{
    const width = 480, height=480
    const scene = new THREE.Scene()
    const camera = new THREE.PerspectiveCamera(45, width/height, 0.1, 1000)
    camera.position.z = 5
    const renderer = new THREE.WebGLRenderer({antialias:true, alpha:true})
    renderer.setSize(width, height)
    mountRef.current.appendChild(renderer.domElement)

    const group = new THREE.Group()
    const bodyGeo = new THREE.SphereGeometry(1.0, 32, 32)
    const mat = new THREE.MeshStandardMaterial({color:0xffc0cb, roughness:0.7})
    const body = new THREE.Mesh(bodyGeo, mat)
    group.add(body)
    scene.add(group)

    const light = new THREE.PointLight(0xffffff, 1)
    light.position.set(5,5,5)
    scene.add(light)
    const ambient = new THREE.AmbientLight(0x222222)
    scene.add(ambient)

    let speed = 0.01, amp=0.02
    if(mood==='anxious'){ speed=0.04; amp=0.08; mat.color.set(0xff8a8a) }
    if(mood==='calm'){ speed=0.008; amp=0.01; mat.color.set(0xffd6e0) }
    if(mood==='happy'){ speed=0.02; amp=0.03; mat.color.set(0xffb6c1) }

    let t=0
    function animate(){
      t += speed
      group.rotation.y = Math.sin(t)*amp
      renderer.render(scene, camera)
      requestAnimationFrame(animate)
    }
    animate()

    return ()=> {
      renderer.dispose()
      mountRef.current.removeChild(renderer.domElement)
    }
  },[mood])

  return <div ref={mountRef} />
}