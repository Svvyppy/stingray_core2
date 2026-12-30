# System architecture

Target functional decomposition. Boxes are responsibilities, not a package list.

~~~mermaid
flowchart TD
    Client[External client] --> API[Public contracts]
    API --> Motion[Motion control]
    API --> Aux[Auxiliary controllers]
    API --> Safety[Safety management]
    Sensors[Devices and firmware] --> HW[Hardware abstraction]
    HW --> Estimate[State estimation]
    Localization[External localization] --> Estimate
    Estimate --> Motion
    Estimate --> API
    Motion -->|Body wrench| Allocation[Thruster allocation]
    Allocation -->|Saturation| Motion
    Allocation -->|Normalized thrust| HW
    Aux --> HW
    HW --> Sensors
    HW --> Health[Component health sources]
    Health --> Safety
    Health --> Diagnostics[Diagnostics]
    Safety -->|Authorization| HW
~~~

For a stabilized request, the client chooses a source and shapes the setpoint.
Core checks the requested combination and its dependencies. Motion control uses qualified
estimates for regulated axes and produces one physical wrench. Allocation translates it
to normalized demands. Device adapters implement the hardware contract.
Independent device protection remains subject to hazard allocation.

Follow [ownership](component-responsibilities.md), [placement](deployment-architecture.md)
and [internal interface semantics](../interfaces/internal-interfaces.md).
