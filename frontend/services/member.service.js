(function () {
  'use strict';

  angular.module('libraryApp').factory('MemberService', ['$http', '$q', 'API_BASE', function ($http, $q, API_BASE) {
    var url = API_BASE + '/members';

    function data(res) { return res.data; }
    function fail(err) {
      var message = (err && err.data && err.data.error)
        || (err && (err.status === 0 || err.status === -1) && 'Cannot reach the server.')
        || 'Something went wrong. Please try again.';
      return $q.reject({ message: message, status: err && err.status });
    }

    return {
      getAll: function (search) {
        var params = {};
        if (search) { params.search = search; }
        return $http.get(url, { params: params }).then(data).catch(fail);
      },
      getById: function (id) {
        return $http.get(url + '/' + id).then(data).catch(fail);
      },
      create: function (member) {
        return $http.post(url, member).then(data).catch(fail);
      }
    };
  }]);
})();