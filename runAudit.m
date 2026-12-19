function results = runAudit
    root = fileparts(mfilename('fullpath'));
    samples = readtable(fullfile(root, 'torque.csv'));
    results = [samples(:,1) screenReturns(samples{:,2:5})];
    disp(results)
    fprintf('Missions to check next  ')
    disp(results.Mission(~results.blocked)')
end
