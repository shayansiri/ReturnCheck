function testAudit
    result = runAudit;
    assert(isequal(result.Mission(~result.blocked), [2; 6]))
    assert(all(result.joint == 2))
    assert(abs(result.peak(1) - 200.881272331604) < 1e-9)

    cases = [-180 0 0 0; 0 181 0 0; 0 0 -190 0; 0 0 0 180.000001];
    check = screenReturns(cases);
    assert(isequal(check.blocked, logical([0; 1; 1; 0])))
    assert(isequal(check.atStart, logical([1; 0; 1; 0])))
    assert(isequal(check.joint, [1; 1; 2; 2]))
end
