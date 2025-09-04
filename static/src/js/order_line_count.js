/** @odoo-module **/
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { usePopover } from "@web/core/popover/popover_hook";
import { Component } from "@odoo/owl";

// Popover Component
export class orderLineCountPopover extends Component {
   setup() {
       this.actionService = useService("action");
   }
}
orderLineCountPopover.template = "sale_order_line_count.OrderLineCountPopOver";

// Main Widget
export class orderLineCountWidget extends Component {
   setup() {
       this.popover = usePopover(this.constructor.components.Popover, { position: "top" });
       this.calcData = {};
   }
   showPopup(ev) {
       this.popover.open(ev.currentTarget, {
           record: this.props.record,
           calcData: this.calcData,
       });
   }
}

// Link Popover Component
orderLineCountWidget.components = { Popover: orderLineCountPopover };

// Link Template
orderLineCountWidget.template = "sale_order_line_count.orderLineCount";

// Register Widget
export const OrderLineCountWidget = {
   component: orderLineCountWidget  // <-- NO DOT HERE
};
registry.category("view_widgets").add("order_line_count_widget", OrderLineCountWidget);
