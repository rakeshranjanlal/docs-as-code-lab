Vehicle Display System Requirements
===================================

Stakeholder Requirements
------------------------

.. stkh_req:: Display Real-Time Vehicle Speed
   :id: STK_DISP_001
   :status: approved
   :tags: display; safety

   The driver shall be able to read the current vehicle speed clearly
   at all times while driving.

.. stkh_req:: Alert Driver on Low Brake Fluid
   :id: STK_DISP_002
   :status: approved
   :tags: display; safety; warning

   The vehicle shall immediately alert the driver if the brake fluid
   level drops below the safe threshold.

.. stkh_req:: Alert Driver on Low Fuel
   :id: STK_DISP_003
   :status: approved
   :tags: display; warning; fuel

   The vehicle shall immediately alert the driver if the vehicle fuel
   level drops below the safe threshold.


System Requirements
-------------------

.. sys_req:: Speedometer Refresh Rate
   :id: SYS_DISP_001
   :status: open
   :tags: display; speedometer
   :links: STK_DISP_001

   The instrument cluster shall read vehicle speed from the CAN bus
   and refresh the speedometer display within 100 ms.

.. sys_req:: Red Brake Warning Indicator
   :id: SYS_DISP_002
   :status: open
   :tags: display; warning
   :links: STK_DISP_002

   The instrument cluster shall illuminate the red brake warning icon
   within 500 ms when the brake fluid sensor reports a low-level fault.

.. sys_req:: Display Brightness Dimming
   :id: SYS_DISP_003
   :status: open
   :tags: display; lighting
   :links: STK_DISP_001

   The display shall automatically dim to 30% brightness when headlights turn on.

.. sys_req:: Low Fuel Indicator
   :id: SYS_DISP_004
   :status: open
   :tags: display; warning; fuel
   :links: STK_DISP_003

   The vehicle display system shall turn on the indicator
   if the fuel level goes below defined threshold.

Test Specifications
-------------------

.. test_spec:: Verify Speedometer Refresh Timing
   :id: TST_DISP_001
   :status: open
   :tags: test; speedometer
   :links: SYS_DISP_001

   Inject simulated CAN speed signals at 60 km/h and verify the display
   updates within 100 ms using a high-speed camera.

.. test_spec:: Verify Brake Fluid Warning Icon
   :id: TST_DISP_002
   :status: open
   :tags: test; warning
   :links: SYS_DISP_002

   Simulate a low brake fluid sensor signal and confirm the red brake
   warning icon turns on within 500 ms.

.. test_spec:: Low Fuel Indicator
   :id: TST_DISP_003
   :status: open
   :tags: test; warning; fuel
   :links: SYS_DISP_004

   Simulate a low fuel signal to vehicle display system and
   confirm the low fuel indicator is turned on