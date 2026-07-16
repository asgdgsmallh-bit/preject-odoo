/* @odoo-module */
//الغرض منو عمل كريت لي ريكورد ادخل المستخجدم البيانات من فورم تظهر لمن المستخدم اضغظ على زر create record تظهر لي فورم بتحتوي على بيانات الproperty المفروض المستخدم املاها واكون في زر حفظ وزر كانسل//
import { Component, useState, OnWillUnmount } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

export class FormView extends Component {
     static template = "app_two.FormView";

     setup(){
        this.state = useState({
           name: "",
           postcode: "",
           date_availability: "",
        });
        this.rpc = useService("rpc");
     }

     ////////////////////////////////////////////////////////////////////
      async createRecord() {
         await this.rpc("/web/dataset/call_kw", {
              model: "property",
              method: "create",
              args: [{name: this.state.name, postcode: this.state.postcode, date_availability: this.state.date_availability}],//هنا بكتب بيانات السجل الدايره انشو
              kwargs: {},//هنا بمرر الحقول الدايراها تتعرض ولو خليتا فاضيه بعرض كل الحقول
         });
            this.props.onRecordCreated();
      };
      /////////////////////////////////////////////////////////////
     cancel() {
         this.state.name = "";
         this.state.postcode = "";
         this.state.date_availability = "";

         this.props.onCancel();
     };
     


}