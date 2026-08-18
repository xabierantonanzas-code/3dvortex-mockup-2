const {
  useEffect,
  useMemo,
  useRef,
  useState
} = React;

// ========== IMAGES (studio renders) ==========
const P = {
  hero: "hero.jpg",
  p1_2: "p1-2.jpg",
  p1_3: "p1-3.jpg",
  p2_1: "p2-1.jpg",
  p2_2: "p2-2.jpg",
  p2_3: "p2-3.jpg",
  p2_4: "p2-4.jpg",
  p2_5: "p2-5.jpg",
  p2_6: "p2-6.jpg",
  p2_7: "p2-7.jpg",
  p2_8: "p2-8.jpg",
  p3_1: "p3-1.jpg",
  p3_2: "p3-2.jpg",
  p3_3: "p3-3.jpg",
  p5_1: "p5-1.jpg",
  p5_2: "p5-2.jpg",
  p5_3: "p5-3.jpg",
  p5_4: "p5-4.jpg",
  pult: "pult-1.jpg"
};
const PN = {
  hall: "pano-hall.jpg",
  court1: "pano-court-01.jpg",
  court2: "pano-court-02.jpg",
  amb1: "pano-amb-01.jpg",
  amb2: "pano-amb-02.jpg",
  amb3: "pano-amb-03.jpg",
  amb4: "pano-amb-04.jpg"
};

// 360° equirectangular panoramas
const PANORAMAS = [{
  id: "court1",
  t: "Ice Rink",
  c: "Silserkugeln",
  src: PN.court1,
  yaw: 0,
  pitch: -2
}, {
  id: "court2",
  t: "Ice Rink — Training",
  c: "Silserkugeln",
  src: PN.court2,
  yaw: 0,
  pitch: -2
}, {
  id: "hall",
  t: "Restaurant",
  c: "Silserkugeln",
  src: PN.hall,
  yaw: 0,
  pitch: -2
}, {
  id: "amb3",
  t: "Living Space",
  c: "Residence 01",
  src: PN.amb3,
  yaw: 0,
  pitch: -2
}, {
  id: "amb1",
  t: "Bedroom",
  c: "Residence 01",
  src: PN.amb1,
  yaw: 0,
  pitch: -2
}, {
  id: "amb2",
  t: "Kitchen",
  c: "Residence 01",
  src: PN.amb2,
  yaw: 0,
  pitch: -2
}, {
  id: "amb4",
  t: "Lounge & Bar",
  c: "Residence 01",
  src: PN.amb4,
  yaw: 0,
  pitch: -2
}];
const PANO_BY_ID = Object.fromEntries(PANORAMAS.map(p => [p.id, p]));

// ========== PROJECTS ==========
const PROJECTS = [{
  slug: "kindergarten-kreuzgut",
  title: "Kindergarten Kreuzgut",
  cat: "Wettbewerb",
  cover: {
    img: P.hero,
    ar: "ar-169",
    fit: "50% 58%"
  },
  has360: false,
  rows: [{
    layout: "full",
    items: [{
      img: P.hero,
      t: "Kindergarten Kreuzgut",
      c: "Wettbewerb · Exterior",
      ar: "ar-169",
      fit: "50% 58%"
    }]
  }, {
    layout: "pair",
    items: [{
      img: P.p1_2,
      t: "Kindergarten Kreuzgut",
      c: "Exterior",
      ar: "ar-43"
    }, {
      img: P.p1_3,
      t: "Kindergarten Kreuzgut",
      c: "Detail",
      ar: "ar-43"
    }]
  }]
}, {
  slug: "residence-01",
  title: "Residence 01",
  cat: "Residential",
  cover: {
    img: P.p2_1,
    ar: "ar-43"
  },
  has360: true,
  rows: [{
    layout: "full",
    items: [{
      img: P.p2_1,
      t: "Residence 01",
      c: "Interior · Bar",
      ar: "ar-169"
    }]
  }, {
    layout: "asym-l",
    items: [{
      img: P.p2_6,
      t: "Residence 01",
      c: "Interior · Living",
      ar: "ar-32"
    }, {
      img: P.p2_2,
      t: "Residence 01",
      c: "Interior · Bedroom",
      ar: "ar-32"
    }]
  }, {
    layout: "pair",
    items: [{
      img: P.p2_3,
      t: "Residence 01",
      c: "Interior · Bathroom",
      ar: "ar-43"
    }, {
      img: P.p2_8,
      t: "Residence 01",
      c: "Exterior",
      ar: "ar-43"
    }]
  }, {
    layout: "trio",
    items: [{
      img: P.p2_4,
      t: "Residence 01",
      c: "Interior · Detail",
      ar: "ar-34"
    }, {
      img: P.p2_5,
      t: "Residence 01",
      c: "Interior · Detail",
      ar: "ar-34"
    }, {
      img: P.p2_7,
      t: "Residence 01",
      c: "Exterior · Dusk",
      ar: "ar-34"
    }]
  }]
}, {
  slug: "silserkugeln",
  title: "Silserkugeln",
  cat: "Sports · Wettbewerb",
  cover: {
    img: P.p3_1,
    ar: "ar-43",
    fit: "50% 45%"
  },
  has360: true,
  rows: [{
    layout: "full",
    items: [{
      img: P.p3_1,
      t: "Silserkugeln",
      c: "Exterior",
      ar: "ar-43",
      fit: "50% 45%"
    }]
  }, {
    layout: "pair",
    items: [{
      img: P.p3_2,
      t: "Silserkugeln",
      c: "Interior · Ice Rink",
      ar: "ar-34"
    }, {
      img: P.p3_3,
      t: "Silserkugeln",
      c: "Exterior",
      ar: "ar-34"
    }]
  }]
}, {
  slug: "arento-mfh",
  title: "Arento MFH",
  cat: "Residential · Marketing",
  cover: {
    img: P.p5_1,
    ar: "ar-43"
  },
  has360: false,
  rows: [{
    layout: "full",
    items: [{
      img: P.p5_1,
      t: "Arento MFH",
      c: "Interior · Living",
      ar: "ar-219",
      fit: "50% 55%"
    }]
  }, {
    layout: "trio",
    items: [{
      img: P.p5_2,
      t: "Arento MFH",
      c: "Interior · Living",
      ar: "ar-32"
    }, {
      img: P.p5_3,
      t: "Arento MFH",
      c: "Interior · Bathroom",
      ar: "ar-32"
    }, {
      img: P.p5_4,
      t: "Arento MFH",
      c: "Interior · Bathroom",
      ar: "ar-32"
    }]
  }]
}, {
  slug: "football-pitch",
  title: "Football Pitch",
  cat: "Sports",
  cover: {
    img: P.pult,
    ar: "ar-43",
    fit: "50% 40%"
  },
  has360: false,
  rows: [{
    layout: "full",
    items: [{
      img: P.pult,
      t: "Football Pitch",
      c: "Sports · Interior",
      ar: "ar-43",
      fit: "50% 40%"
    }]
  }]
}];
const PROJECT_BY_SLUG = Object.fromEntries(PROJECTS.map(p => [p.slug, p]));

// Home shows one cover per project
const HOME_ROWS = [{
  layout: "full",
  items: [PROJECTS[0]]
}, {
  layout: "pair",
  items: [PROJECTS[1], PROJECTS[2]]
}, {
  layout: "pair",
  items: [PROJECTS[3], PROJECTS[4]]
}];

// ========== TWEAKS ==========
const TWEAK_DEFAULTS = /*EDITMODE-BEGIN*/{
  "theme": "dark",
  "accent": "black",
  "headline": "B",
  "serifTitles": true,
  "showStats": false,
  "showTour": true
} /*EDITMODE-END*/;
const ACCENTS = {
  yellow: "#f2c14e",
  coral: "#e86a3a",
  tan: "#b89968",
  black: "var(--ink)"
};
const HEADLINES = {
  A: ["Stop letting your best designs get lost in translation — ", "3DVortex", " turns your concepts into undeniable architectural visualization."],
  B: ["Every pixel, ", "intentional", ". We render the buildings you're about to build."],
  C: ["A Zürich studio for ", "architectural", " clarity — rendered, printed, drafted."]
};

// ========== HOOKS ==========
function useReveal(dep) {
  useEffect(() => {
    const els = document.querySelectorAll(".reveal:not(.in)");
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    }, {
      threshold: .08
    });
    els.forEach(el => io.observe(el));
    return () => io.disconnect();
  }, [dep]);
}
function useRoute() {
  const [hash, setHash] = useState(window.location.hash);
  useEffect(() => {
    const f = () => setHash(window.location.hash);
    window.addEventListener('hashchange', f);
    return () => window.removeEventListener('hashchange', f);
  }, []);
  return hash;
}
function useCounter(target, active, dur = 1500) {
  const [v, setV] = useState(0);
  useEffect(() => {
    if (!active) return;
    let raf, start;
    const tick = t => {
      if (!start) start = t;
      const p = Math.min((t - start) / dur, 1);
      setV(Math.floor(target * (1 - Math.pow(1 - p, 3))));
      if (p < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [target, active, dur]);
  return v;
}

// ========== COMPONENTS ==========
function Nav() {
  const [open, setOpen] = useState(false);
  useEffect(() => {
    document.body.style.overflow = open ? 'hidden' : '';
    return () => {
      document.body.style.overflow = '';
    };
  }, [open]);
  const links = [["#/", "Home"], ["#portfolio", "Projects"], ["#/360", "360° Tour"], ["#services", "Services"], ["#about", "About"], ["#contact", "Contact"]];
  return /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement("nav", {
    className: "nav"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap nav-inner"
  }, /*#__PURE__*/React.createElement("div", {
    className: "nav-left"
  }, /*#__PURE__*/React.createElement("a", {
    href: "#/"
  }, "Home"), /*#__PURE__*/React.createElement("a", {
    href: "#portfolio"
  }, "Projects"), /*#__PURE__*/React.createElement("a", {
    href: "#/360"
  }, "360° Tour"), /*#__PURE__*/React.createElement("a", {
    href: "#services"
  }, "Services"), /*#__PURE__*/React.createElement("a", {
    href: "#about"
  }, "About"), /*#__PURE__*/React.createElement("a", {
    href: "#contact"
  }, "Contact")), /*#__PURE__*/React.createElement("a", {
    className: "nav-logo",
    href: "#/"
  }, /*#__PURE__*/React.createElement("span", {
    className: "dot"
  }), /*#__PURE__*/React.createElement("span", null, "3D", /*#__PURE__*/React.createElement("i", {
    style: {
      fontStyle: 'italic'
    }
  }, "Vortex"))), /*#__PURE__*/React.createElement("div", {
    className: "nav-right"
  }, /*#__PURE__*/React.createElement("span", {
    className: "lang"
  }, /*#__PURE__*/React.createElement("b", null, "EN"), " · DE"), /*#__PURE__*/React.createElement("a", {
    className: "cart"
  }, "Studio · Zürich ↗")), /*#__PURE__*/React.createElement("button", {
    className: `burger ${open ? 'on' : ''}`,
    onClick: () => setOpen(o => !o),
    "aria-label": "Menu"
  }, /*#__PURE__*/React.createElement("span", null), /*#__PURE__*/React.createElement("span", null), /*#__PURE__*/React.createElement("span", null)))), /*#__PURE__*/React.createElement("div", {
    className: `mobile-menu ${open ? 'open' : ''}`
  }, links.map(([h, l]) => /*#__PURE__*/React.createElement("a", {
    key: h,
    href: h,
    onClick: () => setOpen(false)
  }, l)), /*#__PURE__*/React.createElement("div", {
    className: "m-foot"
  }, /*#__PURE__*/React.createElement("span", null, "Aemtlerstrasse 78 · 8003 Zürich"), /*#__PURE__*/React.createElement("span", null, "info@3dvortex.ch · +41 44 203 13 30"), /*#__PURE__*/React.createElement("span", null, "EN · DE"))));
}
function Statement({
  headlineKey
}) {
  const [a, b, c] = HEADLINES[headlineKey] || HEADLINES.A;
  return /*#__PURE__*/React.createElement("section", {
    className: "statement",
    id: "top"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "kicker reveal"
  }, /*#__PURE__*/React.createElement("span", {
    className: "bar"
  }), "Zürich · Architectural Visualization · EST. 2023"), /*#__PURE__*/React.createElement("h1", {
    className: "reveal"
  }, a, /*#__PURE__*/React.createElement("strong", null, b), c), /*#__PURE__*/React.createElement("div", {
    className: "under reveal"
  }, /*#__PURE__*/React.createElement("div", {
    className: "tag"
  }, /*#__PURE__*/React.createElement("b", null, "01 / 05"), " — Selected projects"), /*#__PURE__*/React.createElement("div", {
    className: "tag"
  }, "Scroll to explore →"))));
}
function Tile({
  data,
  onClick,
  idxText,
  always
}) {
  return /*#__PURE__*/React.createElement("div", {
    className: `shot ${data.ar} ${always ? 'cover' : ''}`,
    onClick: onClick
  }, /*#__PURE__*/React.createElement("img", {
    src: data.img,
    alt: data.t,
    loading: "lazy",
    style: {
      objectPosition: data.fit || '50% 50%',
      transform: data.zoom ? 'scale(2.6)' : 'none'
    }
  }), data.pano ? /*#__PURE__*/React.createElement("div", {
    className: "deg-badge"
  }, /*#__PURE__*/React.createElement("span", {
    className: "ic"
  }, "⟳"), " 360° View") : idxText ? /*#__PURE__*/React.createElement("div", {
    className: "idx"
  }, idxText) : null, /*#__PURE__*/React.createElement("div", {
    className: "cap"
  }, /*#__PURE__*/React.createElement("span", {
    className: "ttl"
  }, data.t), /*#__PURE__*/React.createElement("span", {
    className: "chip"
  }, data.c)));
}
function HomeGallery() {
  return /*#__PURE__*/React.createElement("section", {
    className: "cluster",
    id: "portfolio"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, HOME_ROWS.map((row, ri) => /*#__PURE__*/React.createElement("div", {
    key: ri,
    className: `row ${row.layout} reveal`
  }, row.items.map(pr => {
    const n = pr.rows.reduce((a, r) => a + r.items.length, 0);
    return /*#__PURE__*/React.createElement(Tile, {
      key: pr.slug,
      always: true,
      data: {
        ...pr.cover,
        t: pr.title,
        c: `${pr.cat} · ${n} ${n > 1 ? 'Images' : 'Image'}`
      },
      onClick: () => {
        window.location.hash = '#/p/' + pr.slug;
      }
    });
  })))));
}
function ProjectPage({
  slug
}) {
  const pi = Math.max(0, PROJECTS.findIndex(p => p.slug === slug));
  const proj = PROJECTS[pi];
  const imgs = useMemo(() => proj.rows.flatMap(r => r.items), [proj]);
  const [lb, setLb] = useState({
    open: false,
    idx: 0
  });
  const prev = PROJECTS[(pi - 1 + PROJECTS.length) % PROJECTS.length];
  const next = PROJECTS[(pi + 1) % PROJECTS.length];
  return /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement("section", {
    className: "pview"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "kicker reveal"
  }, /*#__PURE__*/React.createElement("span", {
    className: "bar"
  }), "Project · ", String(pi + 1).padStart(2, '0'), " / ", String(PROJECTS.length).padStart(2, '0')), /*#__PURE__*/React.createElement("h1", {
    className: "reveal"
  }, proj.title, /*#__PURE__*/React.createElement("span", {
    className: "dot-end"
  }, ".")), /*#__PURE__*/React.createElement("div", {
    className: "pmeta reveal"
  }, /*#__PURE__*/React.createElement("span", null, proj.cat), /*#__PURE__*/React.createElement("span", null, imgs.length, " ", imgs.length > 1 ? 'Images' : 'Image'), proj.has360 && /*#__PURE__*/React.createElement("a", {
    className: "pill360",
    href: "#/360"
  }, "⟳ View 360° Tour")))), /*#__PURE__*/React.createElement("section", {
    className: "cluster"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, proj.rows.map((row, ri) => /*#__PURE__*/React.createElement("div", {
    key: ri,
    className: `row ${row.layout} reveal`
  }, row.items.map((it, j) => {
    const idx = imgs.indexOf(it);
    return /*#__PURE__*/React.createElement(Tile, {
      key: j,
      data: it,
      idxText: `${String(idx + 1).padStart(2, '0')} / ${String(imgs.length).padStart(2, '0')}`,
      onClick: () => setLb({
        open: true,
        idx
      })
    });
  }))))), /*#__PURE__*/React.createElement("section", {
    className: "pnav"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "pnav-in"
  }, /*#__PURE__*/React.createElement("a", {
    className: "pn",
    href: '#/p/' + prev.slug
  }, /*#__PURE__*/React.createElement("span", {
    className: "lbl"
  }, "← Previous project"), /*#__PURE__*/React.createElement("span", {
    className: "t"
  }, prev.title)), /*#__PURE__*/React.createElement("a", {
    className: "pn next",
    href: '#/p/' + next.slug
  }, /*#__PURE__*/React.createElement("span", {
    className: "lbl"
  }, "Next project →"), /*#__PURE__*/React.createElement("span", {
    className: "t"
  }, next.title))))), /*#__PURE__*/React.createElement(Lightbox, {
    images: imgs,
    open: lb.open,
    idx: lb.idx,
    onClose: () => setLb(v => ({
      ...v,
      open: false
    })),
    onNav: d => setLb(v => ({
      ...v,
      idx: (v.idx + d + imgs.length) % imgs.length
    }))
  }));
}

// ========== 360° VIEWER (Pannellum) ==========
function Pano360({
  src,
  autoRotate = true,
  yaw = 0,
  pitch = 0,
  orientationDefault = false,
  onViewer
}) {
  const ref = useRef(null);
  const viewerRef = useRef(null);
  useEffect(() => {
    if (!ref.current || !window.pannellum) return;
    const isTouch = window.matchMedia('(max-width:1080px)').matches;
    viewerRef.current = window.pannellum.viewer(ref.current, {
      type: "equirectangular",
      panorama: src,
      autoLoad: true,
      autoRotate: autoRotate && !isTouch ? -2 : 0,
      autoRotateInactivityDelay: 3000,
      showZoomCtrl: true,
      showFullscreenCtrl: true,
      compass: false,
      yaw,
      pitch,
      hfov: isTouch ? 85 : 100,
      minHfov: 50,
      maxHfov: 120,
      orientationOnByDefault: orientationDefault,
      backgroundColor: [0.05, 0.04, 0.04]
    });
    onViewer && onViewer(viewerRef.current);
    return () => {
      onViewer && onViewer(null);
      try {
        viewerRef.current && viewerRef.current.destroy();
      } catch (e) {}
    };
  }, [src, autoRotate, yaw, pitch, orientationDefault]);
  return /*#__PURE__*/React.createElement("div", {
    ref: ref,
    className: "pano"
  });
}
function Tour360({
  onPano
}) {
  const [i, setI] = useState(0);
  const active = PANORAMAS[i];
  return /*#__PURE__*/React.createElement("section", {
    className: "tour",
    id: "tour"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "tour-head reveal"
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("div", {
    className: "kicker"
  }, /*#__PURE__*/React.createElement("span", {
    className: "bar"
  }), "360° Experience"), /*#__PURE__*/React.createElement("h2", null, "Step ", /*#__PURE__*/React.createElement("em", null, "inside"), " the render.")), /*#__PURE__*/React.createElement("p", null, "Don't just look at the design — walk through it. Drag to look around, scroll to zoom, and explore each space as if you were standing in it. On your phone, go immersive and look around by simply moving your device.")), /*#__PURE__*/React.createElement("div", {
    className: "pano-frame reveal"
  }, /*#__PURE__*/React.createElement(Pano360, {
    key: active.id,
    src: active.src,
    yaw: active.yaw,
    pitch: active.pitch
  }), /*#__PURE__*/React.createElement("div", {
    className: "pano-tag"
  }, /*#__PURE__*/React.createElement("span", {
    className: "live"
  }), active.t, " · ", active.c), /*#__PURE__*/React.createElement("button", {
    className: "pano-fs",
    onClick: () => onPano(active.id)
  }, "⛶ Immersive view"), /*#__PURE__*/React.createElement("div", {
    className: "pano-hint"
  }, "⟳ Drag to look around · Scroll to zoom"), "          "), /*#__PURE__*/React.createElement("div", {
    className: "scene-tabs"
  }, PANORAMAS.map((s, idx) => /*#__PURE__*/React.createElement("button", {
    key: s.id,
    className: `scene-tab ${i === idx ? 'on' : ''}`,
    onClick: () => setI(idx)
  }, /*#__PURE__*/React.createElement("img", {
    src: s.src,
    alt: s.t,
    style: {
      transform: 'scale(2.4)'
    }
  }), /*#__PURE__*/React.createElement("span", {
    className: "deg"
  }, "360°"), /*#__PURE__*/React.createElement("span", {
    className: "lab"
  }, /*#__PURE__*/React.createElement("span", {
    className: "t"
  }, s.t), /*#__PURE__*/React.createElement("span", {
    className: "c"
  }, s.c)))))));
}
function PanoOverlay({
  panoId,
  onClose
}) {
  const open = !!panoId;
  const pano = panoId ? PANO_BY_ID[panoId] : null;
  const viewerRef = useRef(null);
  const [motion, setMotion] = useState(false);
  // Gyroscope: available on touch devices that expose DeviceOrientationEvent.
  // iOS 13+ requires an explicit permission prompt from a user gesture;
  // Android (and older iOS) can start orientation immediately.
  const motionCapable = typeof window !== 'undefined' && window.matchMedia('(pointer: coarse)').matches && typeof window.DeviceOrientationEvent !== 'undefined';
  const needsPermission = motionCapable && typeof window.DeviceOrientationEvent.requestPermission === 'function';
  useEffect(() => {
    setMotion(false);
  }, [panoId]);
  useEffect(() => {
    const k = e => {
      if (open && e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', k);
    return () => window.removeEventListener('keydown', k);
  }, [open, onClose]);
  const toggleMotion = async () => {
    const v = viewerRef.current;
    if (!v) return;
    if (motion) {
      try {
        v.stopOrientation();
      } catch (e) {}
      setMotion(false);
      return;
    }
    try {
      if (needsPermission) {
        const r = await window.DeviceOrientationEvent.requestPermission();
        if (r !== 'granted') return;
      }
      v.startOrientation();
      setMotion(true);
    } catch (e) {}
  };
  return /*#__PURE__*/React.createElement("div", {
    className: `pano-ov ${open ? 'open' : ''}`
  }, open && /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement("div", {
    className: "stage"
  }, /*#__PURE__*/React.createElement(Pano360, {
    key: pano.id,
    src: pano.src,
    yaw: pano.yaw,
    pitch: pano.pitch,
    autoRotate: false,
    orientationDefault: motionCapable && !needsPermission,
    onViewer: v => {
      viewerRef.current = v;
      if (v && motionCapable && !needsPermission) setMotion(true);
    }
  })), /*#__PURE__*/React.createElement("div", {
    className: "bar"
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("div", {
    className: "t"
  }, pano.t), /*#__PURE__*/React.createElement("div", {
    className: "c"
  }, pano.c, " · 360° Tour")), /*#__PURE__*/React.createElement("div", {
    style: {
      display: 'flex',
      gap: 10,
      alignItems: 'center'
    }
  }, motionCapable && /*#__PURE__*/React.createElement("button", {
    className: `close motion ${motion ? 'on' : ''}`,
    onClick: toggleMotion
  }, motion ? '◉ Motion on' : '◎ Motion'), /*#__PURE__*/React.createElement("button", {
    className: "close",
    onClick: onClose
  }, "Close ✕"))), motionCapable && !motion && /*#__PURE__*/React.createElement("div", {
    className: "pano-hint",
    key: pano.id + '-mhint'
  }, "◎ Tap Motion — move your phone to look around")));
}
function Pull({
  showStats
}) {
  const ref = useRef(null);
  const [active, setActive] = useState(false);
  useEffect(() => {
    if (!ref.current) return;
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) setActive(true);
    }, {
      threshold: .2
    });
    io.observe(ref.current);
    return () => io.disconnect();
  }, []);
  const a = useCounter(6, active);
  const b = useCounter(97, active);
  const c = useCounter(60, active);
  return /*#__PURE__*/React.createElement("section", {
    className: "pull reveal",
    ref: ref
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "body"
  }, "With ", /*#__PURE__*/React.createElement("strong", null, "3DVortex"), ", every detail matters. Our photoreal visualizations don't just showcase design — they tell a story, creating immersive experiences that resonate with your audience."), showStats && /*#__PURE__*/React.createElement("div", {
    className: "stats"
  }, /*#__PURE__*/React.createElement("div", {
    className: "stat"
  }, /*#__PURE__*/React.createElement("div", {
    className: "big"
  }, /*#__PURE__*/React.createElement("em", null, a, "×")), /*#__PURE__*/React.createElement("div", {
    className: "lbl"
  }, "Faster sell‑through", /*#__PURE__*/React.createElement("br", null), "with photoreal renders")), /*#__PURE__*/React.createElement("div", {
    className: "stat"
  }, /*#__PURE__*/React.createElement("div", {
    className: "big"
  }, /*#__PURE__*/React.createElement("em", null, b, "%")), /*#__PURE__*/React.createElement("div", {
    className: "lbl"
  }, "Of buyers rely", /*#__PURE__*/React.createElement("br", null), "on online listings")), /*#__PURE__*/React.createElement("div", {
    className: "stat"
  }, /*#__PURE__*/React.createElement("div", {
    className: "big"
  }, /*#__PURE__*/React.createElement("em", null, "+", c, "%")), /*#__PURE__*/React.createElement("div", {
    className: "lbl"
  }, "Higher engagement", /*#__PURE__*/React.createElement("br", null), "with premium imagery")))));
}
function Marquee() {
  const items = ["Photoreal Rendering", "AI Visualization", "3D Printing", "Technical Drafting", "CAD Restoration", "Mood Frames", "Developer Presentations", "Architectural Dreaming"];
  const Row = () => /*#__PURE__*/React.createElement("span", null, items.map((it, i) => /*#__PURE__*/React.createElement(React.Fragment, {
    key: i
  }, /*#__PURE__*/React.createElement("i", null, it), /*#__PURE__*/React.createElement("span", {
    className: "sep"
  }))));
  return /*#__PURE__*/React.createElement("div", {
    className: "marquee"
  }, /*#__PURE__*/React.createElement("div", {
    className: "track"
  }, /*#__PURE__*/React.createElement(Row, null), /*#__PURE__*/React.createElement(Row, null)));
}
function Services() {
  const list = [{
    n: "01",
    a: "Architectural",
    b: "Renderings",
    d: "From abstract & artistic to highly precise photoreal imagery — each infused with our design signature.",
    tag: "Photoreal · Concept · Mood"
  }, {
    n: "02",
    a: "AI",
    b: "Renderings",
    d: "Sketch‑to‑render in hours. Fine‑tuned materials and illumination ready for pitches, publications and early design rounds.",
    tag: "Concept · Iteration · Pitch"
  }, {
    n: "03",
    a: "3D",
    b: "Printing",
    d: "Tactile, immersive architectural models with accuracy and detail. State‑of‑the‑art printing for architectural studios.",
    tag: "Physical · Scale · Detail"
  }, {
    n: "04",
    a: "Digitalization",
    b: "& Drafting",
    d: "Analog to digital. Hand‑drawn plans become pristine CAD. Precise technical drafting for architecture and engineering.",
    tag: "CAD · Restoration · Precision"
  }];
  return /*#__PURE__*/React.createElement("section", {
    className: "services",
    id: "services"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("h2", {
    className: "reveal"
  }, "Four ways we ", /*#__PURE__*/React.createElement("em", null, "render"), " your practice."), list.map((s, i) => /*#__PURE__*/React.createElement("div", {
    key: i,
    className: "svc-row reveal"
  }, /*#__PURE__*/React.createElement("div", {
    className: "n"
  }, s.n, " / 04"), /*#__PURE__*/React.createElement("div", {
    className: "t"
  }, s.a, " ", /*#__PURE__*/React.createElement("em", null, s.b)), /*#__PURE__*/React.createElement("div", {
    className: "d"
  }, s.d, /*#__PURE__*/React.createElement("div", {
    style: {
      marginTop: 8,
      fontFamily: 'var(--font-mono)',
      fontSize: 11,
      letterSpacing: '.14em',
      textTransform: 'uppercase',
      color: 'var(--muted)'
    }
  }, s.tag)), /*#__PURE__*/React.createElement("div", {
    className: "arr"
  }, "→")))));
}
function CTA() {
  return /*#__PURE__*/React.createElement("section", {
    className: "cta-block"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("h3", null, "Interested in starting a project? Feel free to ", /*#__PURE__*/React.createElement("em", null, "contact us"), " for more information."), /*#__PURE__*/React.createElement("div", {
    className: "links"
  }, /*#__PURE__*/React.createElement("a", {
    className: "link",
    href: "#portfolio"
  }, "All Projects →"), /*#__PURE__*/React.createElement("a", {
    className: "link",
    href: "#contact",
    style: {
      background: 'var(--coral)',
      color: 'var(--bg)',
      borderColor: 'var(--coral)'
    }
  }, "Start a project →"))));
}
function About() {
  return /*#__PURE__*/React.createElement("section", {
    className: "about-sec",
    id: "about"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "grid"
  }, /*#__PURE__*/React.createElement("div", {
    className: "reveal"
  }, /*#__PURE__*/React.createElement("div", {
    className: "kicker"
  }, /*#__PURE__*/React.createElement("span", {
    style: {
      display: 'inline-block',
      width: 24,
      height: 1,
      background: 'var(--muted)',
      verticalAlign: 'middle',
      marginRight: 12
    }
  }), "About · 3DVortex"), /*#__PURE__*/React.createElement("h2", null, "A studio of architects, engineers & ", /*#__PURE__*/React.createElement("em", null, "image‑makers"), ".")), /*#__PURE__*/React.createElement("div", {
    className: "reveal"
  }, /*#__PURE__*/React.createElement("p", null, "Located in the dynamic heart of Zürich, our team comprises passionate architects and engineers who are experts in their field — and deeply understand the needs and challenges of architectural studios."), /*#__PURE__*/React.createElement("p", null, "Our journey has been enriched by enthusiasm for emerging technologies and a commitment to precision and innovation. We stand as a partner to architectural practices, offering services designed to enhance project efficiency and creativity, one pixel at a time."), /*#__PURE__*/React.createElement("div", {
    className: "facts"
  }, /*#__PURE__*/React.createElement("div", {
    className: "r"
  }, /*#__PURE__*/React.createElement("div", {
    className: "k"
  }, "Founded"), /*#__PURE__*/React.createElement("div", null, "2023 — Zürich, Switzerland")), /*#__PURE__*/React.createElement("div", {
    className: "r"
  }, /*#__PURE__*/React.createElement("div", {
    className: "k"
  }, "Practice"), /*#__PURE__*/React.createElement("div", null, "Architects · Engineers · Visualization")), /*#__PURE__*/React.createElement("div", {
    className: "r"
  }, /*#__PURE__*/React.createElement("div", {
    className: "k"
  }, "Clients"), /*#__PURE__*/React.createElement("div", null, "Architectural studios · Developers · Private commissions")), /*#__PURE__*/React.createElement("div", {
    className: "r"
  }, /*#__PURE__*/React.createElement("div", {
    className: "k"
  }, "Languages"), /*#__PURE__*/React.createElement("div", null, "Deutsch · English · Italiano")))))));
}
function Contact() {
  const [sent, setSent] = useState(false);
  return /*#__PURE__*/React.createElement("section", {
    className: "contact",
    id: "contact"
  }, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "grid"
  }, /*#__PURE__*/React.createElement("div", {
    className: "reveal"
  }, /*#__PURE__*/React.createElement("div", {
    style: {
      fontFamily: 'var(--font-mono)',
      fontSize: 11,
      letterSpacing: '.22em',
      textTransform: 'uppercase',
      color: 'var(--muted)',
      marginBottom: 20
    }
  }, "Contact Us · We'd love to hear from you"), /*#__PURE__*/React.createElement("h2", null, "Let's ", /*#__PURE__*/React.createElement("em", null, "render"), " the building you're about to build."), /*#__PURE__*/React.createElement("div", {
    className: "addr"
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("div", {
    className: "k"
  }, "Studio"), /*#__PURE__*/React.createElement("div", {
    className: "v"
  }, "Aemtlerstrasse 78", /*#__PURE__*/React.createElement("br", null), "8003 Zürich")), /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("div", {
    className: "k"
  }, "Reach us"), /*#__PURE__*/React.createElement("div", {
    className: "v"
  }, "info@3dvortex.ch", /*#__PURE__*/React.createElement("br", null), "+41 44 203 13 30")))), /*#__PURE__*/React.createElement("form", {
    className: "reveal",
    onSubmit: e => {
      e.preventDefault();
      setSent(true);
    }
  }, /*#__PURE__*/React.createElement("div", {
    className: "row2"
  }, /*#__PURE__*/React.createElement("input", {
    required: true,
    placeholder: "Name *"
  }), /*#__PURE__*/React.createElement("input", {
    required: true,
    type: "email",
    placeholder: "Email *"
  })), /*#__PURE__*/React.createElement("input", {
    placeholder: "Practice / Company"
  }), /*#__PURE__*/React.createElement("textarea", {
    placeholder: "Tell us about the project — scale, timeline, type of deliverable.",
    rows: 4
  }), /*#__PURE__*/React.createElement("button", {
    type: "submit"
  }, sent ? "Sent ✓ Thank you" : "Send message →")))));
}
function Footer() {
  return /*#__PURE__*/React.createElement("footer", null, /*#__PURE__*/React.createElement("div", {
    className: "wrap"
  }, /*#__PURE__*/React.createElement("div", {
    className: "foot-grid"
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("h5", null, "3DVortex — Zürich"), /*#__PURE__*/React.createElement("p", {
    style: {
      color: 'var(--ink-2)',
      fontSize: 14,
      lineHeight: 1.65,
      maxWidth: '40ch',
      margin: 0
    }
  }, "Architectural visualization, AI rendering, 3D printing and technical drafting for architectural studios.")), /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("h5", null, "Menu"), /*#__PURE__*/React.createElement("ul", null, /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#/"
  }, "Home")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#portfolio"
  }, "Projects")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#/360"
  }, "360° Tour")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#services"
  }, "Services")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#about"
  }, "About")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#contact"
  }, "Contact")))), /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("h5", null, "Contact"), /*#__PURE__*/React.createElement("ul", null, /*#__PURE__*/React.createElement("li", null, "Aemtlerstrasse 78"), /*#__PURE__*/React.createElement("li", null, "8003 Zürich, CH"), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "mailto:info@3dvortex.ch"
  }, "info@3dvortex.ch")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "tel:+41442031330"
  }, "+41 44 203 13 30")))), /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("h5", null, "Follow"), /*#__PURE__*/React.createElement("ul", null, /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#"
  }, "Instagram")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#"
  }, "LinkedIn")), /*#__PURE__*/React.createElement("li", null, /*#__PURE__*/React.createElement("a", {
    href: "#"
  }, "Facebook"))))), /*#__PURE__*/React.createElement("div", {
    className: "big-mark"
  }, "3D", /*#__PURE__*/React.createElement("em", null, "Vortex"), "."), /*#__PURE__*/React.createElement("div", {
    className: "foot-bot"
  }, /*#__PURE__*/React.createElement("div", null, "© 3DVortex 2026. All rights reserved."), /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("a", {
    href: "#"
  }, "Legal Details"), " · ", /*#__PURE__*/React.createElement("a", {
    href: "#"
  }, "Privacy Policy")))));
}
function Lightbox({
  images,
  open,
  idx,
  onClose,
  onNav
}) {
  useEffect(() => {
    const k = e => {
      if (!open) return;
      if (e.key === 'Escape') onClose();
      if (e.key === 'ArrowRight') onNav(1);
      if (e.key === 'ArrowLeft') onNav(-1);
    };
    window.addEventListener('keydown', k);
    return () => window.removeEventListener('keydown', k);
  }, [open, onClose, onNav]);
  const p = images[idx] || images[0];
  if (!p) return null;
  return /*#__PURE__*/React.createElement("div", {
    className: `lb ${open ? 'open' : ''}`,
    onClick: onClose
  }, /*#__PURE__*/React.createElement("button", {
    className: "close",
    onClick: e => {
      e.stopPropagation();
      onClose();
    }
  }, "Close ✕"), /*#__PURE__*/React.createElement("button", {
    className: "nav-btn prev",
    onClick: e => {
      e.stopPropagation();
      onNav(-1);
    }
  }, "‹"), /*#__PURE__*/React.createElement("button", {
    className: "nav-btn next",
    onClick: e => {
      e.stopPropagation();
      onNav(1);
    }
  }, "›"), /*#__PURE__*/React.createElement("img", {
    src: p.img,
    alt: p.t,
    onClick: e => e.stopPropagation()
  }), /*#__PURE__*/React.createElement("div", {
    className: "meta"
  }, /*#__PURE__*/React.createElement("div", {
    className: "t"
  }, p.t), /*#__PURE__*/React.createElement("div", {
    className: "c"
  }, p.c)));
}
function Tweaks({
  values,
  onChange,
  visible
}) {
  const set = (k, v) => onChange({
    ...values,
    [k]: v
  });
  return /*#__PURE__*/React.createElement("div", {
    className: `tweaks ${visible ? 'show' : ''}`
  }, /*#__PURE__*/React.createElement("h5", null, "Tweaks ", /*#__PURE__*/React.createElement("span", {
    style: {
      color: 'var(--muted)'
    }
  }, "live")), /*#__PURE__*/React.createElement("div", {
    className: "g"
  }, /*#__PURE__*/React.createElement("div", {
    className: "lbl"
  }, "Theme"), /*#__PURE__*/React.createElement("div", {
    className: "pills"
  }, ["light", "tan", "dark"].map(t => /*#__PURE__*/React.createElement("button", {
    key: t,
    className: `pill ${values.theme === t ? 'on' : ''}`,
    onClick: () => set('theme', t)
  }, t)))), /*#__PURE__*/React.createElement("div", {
    className: "g"
  }, /*#__PURE__*/React.createElement("div", {
    className: "lbl"
  }, "Accent color"), /*#__PURE__*/React.createElement("div", {
    className: "sw"
  }, Object.entries(ACCENTS).map(([k, v]) => /*#__PURE__*/React.createElement("button", {
    key: k,
    className: `s ${values.accent === k ? 'on' : ''}`,
    style: {
      background: v
    },
    onClick: () => set('accent', k),
    title: k
  })))), /*#__PURE__*/React.createElement("div", {
    className: "g"
  }, /*#__PURE__*/React.createElement("div", {
    className: "lbl"
  }, "Headline"), /*#__PURE__*/React.createElement("div", {
    className: "pills"
  }, ["A", "B", "C"].map(h => /*#__PURE__*/React.createElement("button", {
    key: h,
    className: `pill ${values.headline === h ? 'on' : ''}`,
    onClick: () => set('headline', h)
  }, "Var ", h)))), /*#__PURE__*/React.createElement("div", {
    className: "g"
  }, /*#__PURE__*/React.createElement("div", {
    className: "lbl"
  }, "Stats block"), /*#__PURE__*/React.createElement("div", {
    className: "pills"
  }, /*#__PURE__*/React.createElement("button", {
    className: `pill ${values.showStats ? 'on' : ''}`,
    onClick: () => set('showStats', !values.showStats)
  }, values.showStats ? 'Visible' : 'Hidden'))));
}

// ========== APP ==========
function App() {
  const [tw, setTw] = useState(TWEAK_DEFAULTS);
  const [tweakVis, setTweakVis] = useState(false);
  const [panoId, setPanoId] = useState(null);
  const route = useRoute();
  let view = 'home',
    slug = null;
  if (route.indexOf('#/360') === 0) view = 'tour';else if (route.indexOf('#/p/') === 0) {
    view = 'project';
    slug = route.slice(4);
  }
  useReveal(route);

  // scroll: section anchors on home, top of page otherwise
  useEffect(() => {
    if (view === 'home' && route && route.indexOf('#/') !== 0) {
      const el = document.getElementById(route.slice(1));
      if (el) {
        setTimeout(() => el.scrollIntoView({
          behavior: 'smooth'
        }), 60);
        return;
      }
    }
    window.scrollTo(0, 0);
  }, [route]);
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', tw.theme);
    document.documentElement.style.setProperty('--coral', ACCENTS[tw.accent] || ACCENTS.coral);
    document.documentElement.style.setProperty('--accent', ACCENTS[tw.accent] || ACCENTS.coral);
  }, [tw.theme, tw.accent]);
  useEffect(() => {
    const onMsg = e => {
      if (!e.data || !e.data.type) return;
      if (e.data.type === '__activate_edit_mode') setTweakVis(true);
      if (e.data.type === '__deactivate_edit_mode') setTweakVis(false);
    };
    window.addEventListener('message', onMsg);
    window.parent.postMessage({
      type: '__edit_mode_available'
    }, '*');
    return () => window.removeEventListener('message', onMsg);
  }, []);
  useEffect(() => {
    const k = e => {
      const tag = document.activeElement && document.activeElement.tagName || '';
      if ((e.key === 't' || e.key === 'T') && !/INPUT|TEXTAREA/.test(tag)) setTweakVis(v => !v);
    };
    window.addEventListener('keydown', k);
    return () => window.removeEventListener('keydown', k);
  }, []);
  const updateTw = next => {
    setTw(next);
    window.parent.postMessage({
      type: '__edit_mode_set_keys',
      edits: next
    }, '*');
  };
  return /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement(Nav, null), view === 'home' && /*#__PURE__*/React.createElement(React.Fragment, null, /*#__PURE__*/React.createElement(Statement, {
    headlineKey: tw.headline
  }), /*#__PURE__*/React.createElement(HomeGallery, null), /*#__PURE__*/React.createElement(Pull, {
    showStats: tw.showStats
  }), /*#__PURE__*/React.createElement(Marquee, null), /*#__PURE__*/React.createElement(Services, null), /*#__PURE__*/React.createElement(CTA, null), /*#__PURE__*/React.createElement(About, null), /*#__PURE__*/React.createElement(Contact, null)), view === 'project' && /*#__PURE__*/React.createElement(ProjectPage, {
    key: slug,
    slug: slug
  }), view === 'tour' && /*#__PURE__*/React.createElement(Tour360, {
    onPano: setPanoId
  }), /*#__PURE__*/React.createElement(Footer, null), /*#__PURE__*/React.createElement(PanoOverlay, {
    panoId: panoId,
    onClose: () => setPanoId(null)
  }), /*#__PURE__*/React.createElement(Tweaks, {
    values: tw,
    onChange: updateTw,
    visible: tweakVis
  }));
}
ReactDOM.createRoot(document.getElementById('root')).render(/*#__PURE__*/React.createElement(App, null));
