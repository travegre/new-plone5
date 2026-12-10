/* Consistent Slovenian alphabetical order for native public employee selectors. */
(function () {
  'use strict';
  function key(text) {
    return String(text || '').toLocaleLowerCase().replace(/č/g, 'c~')
      .replace(/š/g, 's~').replace(/ž/g, 'z~');
  }
  function sort(select) {
    var options = Array.prototype.slice.call(select.options);
    var empty = options.filter(function (option) { return option.value === ''; });
    var people = options.filter(function (option) { return option.value !== ''; });
    people.sort(function (a, b) {
      var x = key(a.text), y = key(b.text);
      return x < y ? -1 : (x > y ? 1 : 0);
    });
    var selected = options.filter(function (option) { return option.selected; });
    empty.concat(people).forEach(function (option) { select.appendChild(option); });
    options.forEach(function (option) { option.selected = selected.indexOf(option) !== -1; });
  }
  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('select.imi-staff-sorted'), sort);
    Array.prototype.forEach.call(document.querySelectorAll('.imi-duty-change-request .legacy-easyform-wrap select:not(.imi-staff-sorted)'), function (select) {
      if (!select.querySelector('optgroup')) { sort(select); }
    });
    Array.prototype.forEach.call(document.querySelectorAll('.imi-duty-change-request .legacy-easyform-wrap input[type="submit"], .imi-duty-change-request .legacy-easyform-wrap button[type="submit"]'), function (button) {
      if (button.name !== 'form.buttons.submit') { return; }
      if (button.tagName === 'INPUT') { button.value = 'Pošlji'; }
      else { button.textContent = 'Pošlji'; }
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
}());
