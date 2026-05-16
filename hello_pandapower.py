import pandapower as pp
import pandapower.networks as pn

net = pn.create_cigre_network_mv()
pp.runpp(net)

print("=== Bus Voltages ===")
print(net.res_bus[['vm_pu', 'va_degree']])
print("\nLoad flow converged successfully.")
git add .
git commit -m "Add pandapower hello world - first load flow confirmed working"
git push