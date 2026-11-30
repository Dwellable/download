// Guides: load analytics once the page is usable, and record clicks on the guide's call to action.
(function(){
  var guide = location.pathname.replace(/^\/guides\/?/, "").replace(/\.html$/, "") || "index";
  var AQ = [], ready = false;
  window.dataLayer = window.dataLayer || []; function gtag(){ dataLayer.push(arguments); }
  function track(name, props){
    props = Object.assign({ guide: guide }, props || {});
    if(!ready){ AQ.push([name, props]); return; }
    try{ gtag("event", name, props); }catch(e){}
    try{ amplitude.track(name, props); }catch(e){}
  }
  function load(src){ var s = document.createElement("script"); s.async = true; s.src = src; document.head.appendChild(s); return s; }
  function loadAnalytics(){
    if(ready) return; ready = true;
    load("https://www.googletagmanager.com/gtag/js?id=G-WBNM828NCM");
    gtag("js", new Date()); gtag("config", "G-WBNM828NCM");
    var a = load("https://cdn.amplitude.com/libs/analytics-browser-2.3.3-min.js.gz");
    a.onload = function(){
      try{ amplitude.init("d5dc4f1beae8e0a5f613f4953f200ade", { defaultTracking: true }); }catch(e){}
      AQ.splice(0).forEach(function(x){ try{ amplitude.track(x[0], x[1]); }catch(e){} });
    };
    AQ.forEach(function(x){ try{ gtag("event", x[0], x[1]); }catch(e){} });
  }
  function whenIdle(f){ (window.requestIdleCallback || function(cb){ setTimeout(cb, 1200); })(f, { timeout: 3000 }); }
  if(document.readyState === "complete") whenIdle(loadAnalytics); else addEventListener("load", function(){ whenIdle(loadAnalytics); });
  ["pointerdown", "keydown", "scroll"].forEach(function(ev){ addEventListener(ev, loadAnalytics, { once: true, passive: true }); });
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[data-cta]");
    if(a) track("guide_cta_clicked", { cta: a.getAttribute("data-cta") });
  });
  // "Get Dwellable": phones go straight to their app store; everyone else to the homepage sign-up.
  var ua = navigator.userAgent;
  var store = /iPhone|iPad|iPod/.test(ua) ? "https://apps.apple.com/app/id6444394386"
            : /Android/.test(ua) ? "https://play.google.com/store/apps/details?id=com.dwellable" : null;
  if(store) document.querySelectorAll("a[data-get]").forEach(function(a){ a.href = store; });
  track("guide_viewed");
})();
