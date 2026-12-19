function result = screenReturns(torque, limit)
    if nargin < 2
        limit = 180;
    end
    validateattributes(limit, {'double'}, {'real','finite','scalar','positive'})
    validateattributes(torque, {'double'}, {'real','finite','ncols',4,'nonempty'})

    [peak, index] = max(abs(torque), [], 2);
    joint = ceil(index / 2);
    atStart = mod(index, 2) == 1;
    margin = limit - peak;
    blocked = peak / limit - 1 > 1e-8;
    result = table(peak, joint, atStart, margin, blocked);
end
