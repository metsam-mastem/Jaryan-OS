import * as THREE from 'three';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import './style.css';

gsap.registerPlugin(ScrollTrigger);

const canvas = document.querySelector('#space-canvas');
const altitude = document.querySelector('#altitude');
const phaseLabel = document.querySelector('#phase-label');
const hudPhase = document.querySelector('#hud-phase');
const progressBar = document.querySelector('#progress-bar');
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

let renderer;
let earth;
let cloudShell;
let starField;
let animationFrameActive = true;

function makeEarthTexture() {
  const c = document.createElement('canvas');
  c.width = 2048;
  c.height = 1024;
  const ctx = c.getContext('2d');
  const g = ctx.createLinearGradient(0, 0, 0, 1024);
  g.addColorStop(0, '#0b2b48');
  g.addColorStop(.5, '#17618a');
  g.addColorStop(1, '#061c32');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, c.width, c.height);
  ctx.fillStyle = '#638b78';
  const land = [
    [[160,220],[250,150],[350,175],[390,250],[340,330],[300,420],[240,400],[205,315]],
    [[420,480],[500,450],[540,520],[510,660],[465,800],[420,690],[390,560]],
    [[900,180],[1030,140],[1150,190],[1220,280],[1160,360],[1050,340],[980,285]],
    [[1100,380],[1180,420],[1210,560],[1150,700],[1080,620],[1040,480]],
    [[1350,250],[1500,210],[1650,260],[1700,360],[1590,400],[1470,340]],
    [[1530,470],[1650,460],[1720,540],[1640,640],[1550,610]]
  ];
  for (const poly of land) {
    ctx.beginPath();
    poly.forEach(([x,y],i) => i ? ctx.lineTo(x,y) : ctx.moveTo(x,y));
    ctx.closePath();
    ctx.fill();
  }
  ctx.globalAlpha = .12;
  ctx.strokeStyle = '#d5f1ff';
  for (let y=0;y<1024;y+=48) {
    ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(2048,y+Math.sin(y)*22); ctx.stroke();
  }
  ctx.globalAlpha = 1;
  return new THREE.CanvasTexture(c);
}

function initScene() {
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'low-power' });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, window.innerWidth < 700 ? 1.35 : 1.8));
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.outputColorSpace = THREE.SRGBColorSpace;

    const scene = new THREE.Scene();
    scene.fog = new THREE.FogExp2(0x050a12, .012);
    const camera = new THREE.PerspectiveCamera(42, window.innerWidth/window.innerHeight, .1, 100);
    camera.position.set(0, 0, 8);

    const globe = new THREE.Group();
    scene.add(globe);
    const earthGeo = new THREE.SphereGeometry(2.35, 64, 48);
    const earthMat = new THREE.MeshPhongMaterial({
      map: makeEarthTexture(),
      shininess: 12,
      specular: new THREE.Color(0x6da9c5)
    });
    earth = new THREE.Mesh(earthGeo, earthMat);
    earth.position.set(1.05, -.25, -2.3);
    globe.add(earth);

    cloudShell = new THREE.Mesh(
      new THREE.SphereGeometry(2.4, 48, 36),
      new THREE.MeshBasicMaterial({ color: 0x9bd5ed, transparent: true, opacity: .10, wireframe: true })
    );
    cloudShell.position.copy(earth.position);
    globe.add(cloudShell);

    const atmosphere = new THREE.Mesh(
      new THREE.SphereGeometry(2.52, 48, 36),
      new THREE.MeshBasicMaterial({ color: 0x58b8ed, transparent: true, opacity: .09, side: THREE.BackSide })
    );
    atmosphere.position.copy(earth.position);
    globe.add(atmosphere);

    const starCount = window.innerWidth < 700 ? 650 : 1500;
    const positions = new Float32Array(starCount * 3);
    for (let i=0;i<starCount;i++) {
      positions[i*3] = (Math.random()-.5)*34;
      positions[i*3+1] = (Math.random()-.5)*22;
      positions[i*3+2] = (Math.random()-.5)*28 - 5;
    }
    const starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute('position', new THREE.BufferAttribute(positions,3));
    starField = new THREE.Points(starGeo,new THREE.PointsMaterial({ color:0xb8dff0,size:.025,transparent:true,opacity:.8 }));
    scene.add(starField);

    scene.add(new THREE.AmbientLight(0x7897ad, 1.2));
    const key = new THREE.DirectionalLight(0xd9f4ff, 2.2);
    key.position.set(-4, 5, 8);
    scene.add(key);

    const state = { z:8, x:0, y:0, earthScale:1, cloudOpacity:.10 };
    if (!reduceMotion) {
      gsap.to(state, {
        z: 5.2, x: .3, y: -.25, earthScale: 1.08, cloudOpacity: .2,
        ease: 'none',
        scrollTrigger: {
          trigger: 'main',
          start: 'top top',
          end: 'bottom bottom',
          scrub: 1.1
        }
      });
      gsap.to(earth.rotation, { y: 1.2, x: .12, ease:'none', scrollTrigger:{trigger:'main',start:'top top',end:'bottom bottom',scrub:1.4} });
    }

    function render() {
      if (!animationFrameActive) return;
      camera.position.set(state.x, state.y, state.z);
      camera.lookAt(.6,-.2,-1.7);
      earth.scale.setScalar(state.earthScale);
      cloudShell.material.opacity = state.cloudOpacity;
      if (starField) starField.rotation.y += .00008;
      renderer.render(scene,camera);
    }
    renderer.setAnimationLoop(render);

    window.addEventListener('resize', () => {
      camera.aspect = window.innerWidth/window.innerHeight;
      camera.updateProjectionMatrix();
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, window.innerWidth < 700 ? 1.35 : 1.8));
      renderer.setSize(window.innerWidth,window.innerHeight);
    });

    document.addEventListener('visibilitychange', () => {
      animationFrameActive = !document.hidden;
      if (!animationFrameActive) renderer.setAnimationLoop(null);
      else renderer.setAnimationLoop(render);
    });
  } catch (error) {
    console.warn('WebGL scene unavailable; HTML narrative remains active.', error);
    canvas.hidden = true;
  }
}

function initNarrative() {
  const chapters = [...document.querySelectorAll('.chapter')];
  chapters.forEach((chapter, index) => {
    ScrollTrigger.create({
      trigger: chapter,
      start: 'top center',
      end: 'bottom center',
      onEnter: () => setPhase(chapter.dataset.phase, index),
      onEnterBack: () => setPhase(chapter.dataset.phase, index)
    });
    const copy = chapter.querySelector('.chapter-copy, .hero-copy, .destination-content');
    if (copy && !reduceMotion && index > 0) {
      gsap.fromTo(copy, { y: 36, opacity: .55 }, {
        y: 0, opacity: 1, duration: 1, ease: 'power2.out',
        scrollTrigger: { trigger: chapter, start: 'top 72%', once: true }
      });
    }
  });

  ScrollTrigger.create({
    trigger: 'main',
    start: 'top top',
    end: 'bottom bottom',
    onUpdate: self => {
      progressBar.style.width = (self.progress * 100).toFixed(2) + '%';
      const meters = Math.round(400000 * (1 - self.progress) + 35);
      altitude.innerHTML = meters.toLocaleString('en-US') + ' <small>M</small>';
    }
  });
}
function setPhase(phase, index) {
  phaseLabel.textContent = phase + ' / ONLINE';
  hudPhase.textContent = String(index + 1).padStart(2,'0') + ' / ' + phase;
}

initScene();
initNarrative();
window.addEventListener('load', () => ScrollTrigger.refresh());
