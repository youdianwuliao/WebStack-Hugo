/* 逛过 / 收过哪些站 —— 首页与「跳跳乐」共用。
 * jgVisited：真的点开过（首页站点卡点击时写）
 * jgFound  ：游戏里收进过（铜钱＝没逛过的站，收到只记「发现」）
 * 分开存是为了别把「玩了一局」算成「逛过 N 个站」。
 * 普通 script，挂 window.SiteVisited。
 */
(function (root) {
  'use strict';
  var MAX = 600;

  function makeStore(key) {
    var list = null;
    function load() {
      if (list) return list;
      list = [];
      try {
        var arr = JSON.parse(localStorage.getItem(key) || '[]');
        if (Object.prototype.toString.call(arr) === '[object Array]') {
          for (var i = 0; i < arr.length; i++) {
            if (typeof arr[i] === 'string' && arr[i]) list.push(arr[i]);
          }
        }
      } catch (e) { list = []; }
      return list;
    }
    function save() {
      try { localStorage.setItem(key, JSON.stringify(list.slice(-MAX))); } catch (e) {}
    }
    return {
      has: function (url) { return !!url && load().indexOf(url) > -1; },
      add: function (url) {
        if (!url) return false;
        var l = load();
        if (l.indexOf(url) > -1) return false;
        l.push(url);
        save();
        return true;
      },
      count: function () { return load().length; },
      clear: function () { list = []; save(); }
    };
  }

  var seen = makeStore('jgVisited');
  var found = makeStore('jgFound');

  root.SiteVisited = {
    // 逛过
    has: function (u) { return seen.has(u); },
    mark: function (u) { return seen.add(u); },
    count: function () { return seen.count(); },
    // 收进过
    isFound: function (u) { return found.has(u); },
    markFound: function (u) { return found.add(u); },
    foundCount: function () { return found.count(); },
    clear: function () { seen.clear(); found.clear(); }
  };
})(window);
