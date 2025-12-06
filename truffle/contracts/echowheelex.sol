// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract echowheelex {

    struct Request {
        string plid;
        string vehicle_id;
        string date;
        string types;
        uint rid;
        uint sdid;
    }

    struct Suspicious {
        uint plid;
        uint vehicle_id;
        string types;
        string sus_act;
        string date;
        string place;
    }

    Request[] public requests;
    Suspicious[] public suspicious_list;

    function addrequest(string memory _plid, string memory _vehicle_id, string memory _date, string memory _types, uint _rid, uint _sdid) public {
        requests.push(Request(_plid, _vehicle_id, _date, _types, _rid, _sdid));
    }

    function addsuspicious(uint _plid, uint _vehicle_id, string memory _types, string memory _sus_act, string memory _date, string memory _place) public {
        suspicious_list.push(Suspicious(_plid, _vehicle_id, _types, _sus_act, _date, _place));
    }
}