(function () {
  'use strict';

  angular.module('libraryApp').controller('MemberListController', ['MemberService', 'ToastService', function (MemberService, ToastService) {
    var vm = this;

    vm.members = [];
    vm.search = '';
    vm.loading = true;
    vm.error = null;
    vm.createDialog = null;

    vm.load = function () {
      vm.loading = true;
      vm.error = null;
      return MemberService.getAll(vm.search)
        .then(function (m) { vm.members = m; })
        .catch(function (err) { vm.error = err.message; })
        .finally(function () { vm.loading = false; });
    };

    vm.openCreate = function () {
      vm.createDialog = { name: '', phone: '', error: null, busy: false };
    };
    vm.closeCreate = function () { vm.createDialog = null; };

    vm.confirmCreate = function () {
      var d = vm.createDialog;
      if (!d || d.busy) { return; }
      if (!d.name.trim()) {
        d.error = 'Name is required';
        return;
      }
      d.busy = true;
      d.error = null;
      MemberService.create({ name: d.name.trim(), phone: d.phone.trim() || null })
        .then(function (m) {
          ToastService.success('Member "' + m.name + '" added');
          vm.createDialog = null;
          vm.load();
        })
        .catch(function (err) {
          d.busy = false;
          d.error = err.message;
        });
    };

    vm.load();
  }]);
})();