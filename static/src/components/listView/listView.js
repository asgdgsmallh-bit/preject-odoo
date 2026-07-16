/* @odoo-module */

import { Component, useState, onWillUnmount } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { FormView } from "@app_two/components/formView/formView";


export class ListViewAction extends Component {
     static template = "app_two.ListView";//listview.js الفي ملف ال  templates دا اسم ال
     //اي حاحه بستخدمه في الكود يجب ان تعرف في ال  setup//
     static components = { FormView }
     setup(){
        this.state = useState({
           'records': []
        });
        this.orm = useService("orm");
        this.rpc = useService("rpc");
        this.loadRecords();


        this.intervalId = setInterval(() => {this.loadRecords()},3000);// بتستقبل رقم هو الزمن وداله بتنفذ الداله كل 3000 ملي ثاانيه  setinterval  الداله
         this.onRecordCreated = this.onRecordCreated.bind(this);
         onWillUnmount(() => {clearInterval(this.intervalId )});
     };
//////////////////////هنا باستخدام ال  Http  لعرض كل السجلات زي التري //////////////////////////////////////////////
//     async loadRecords() {
//       const result = await this.orm.searchRead("property", [], []);//بقرا لي البيانات الدخلة المستخدم وترجعه لي
//       console.log(result);
//       this.state.records = result;
//     };
//////////////////////////////////////////////////////////////////

///////////////////////////////////////////////نفس عمل الداله الفوق بس باستخدام الRPC بدلا عن الHttp//////////////method read record////////////////
      async loadRecords() {// الداله دي بتعمل ابديت لي اللست فيو
        const result = await this.rpc("/web/dataset/call_kw", {
              model: "property",
              method: "search_read",
              args: [[]],//[[]]كدا بديني كل الحقول هنا بمرر الدومين يعني الشرط البتحققو الحقول لو خليتو فاضي بعرض كل الحقول
              kwargs: {fields: ['id', 'name', 'postcode', 'date_availability']}//هنا بمرر الحقول الدايراها تتعرض ولو خليتا فاضيه بعرض كل الحقول
        });
        console.log(result);
        this.state.records = result;
      };
////////////////////////لانشاء ريكود من داخل الجافا اسكربت//////////////////////////////////////  في الجافا اسكربت يعني انا مافي البايثون انا داخل الكمبوننت method create record////////////////////////
       async createRecord() {
         await this.rpc("/web/dataset/call_kw", {
              model: "property",
              method: "create",
              args: [{name: "new property", postcode: "12334", date_availability: "2025-04-2"}],//هنا بكتب بيانات السجل الدايره انشو
              kwargs: {},//هنا بمرر الحقول الدايراها تتعرض ولو خليتا فاضيه بعرض كل الحقول
              })
              this.loadRecords();
        };
//////////////////////////////////////////method delete record//////////////////////////////////////////////////////////////
         async deleteRecord(recordId) {
             await this.rpc("/web/dataset/call_kw", {
                model: "property",
                method: "unlink",
                args: [recordId],//هنا بكتب الايدي حق الريكورد الانا عايزه امسحو
                kwargs: {},//هنا بمرر الحقول الدايراها تتعرض ولو خليتا فاضيه بعرض كل الحقول
              })
              this.loadRecords();
        };
/////////////////////////////////دي الداله البتظهر الفورم///////////////////////////////////////////////////////////
        toggleCreateForm() {
           console.log("inside toggleCreateForm method");
           this.state.showCreateForm = !this.state.showCreateForm;
           console.log(this.state.showCreateForm);
        }
//////////////////////////////////الداله دي عمله انو بعد اضغط حفظ في الفوم تقوم تقفل الفورم وتعمل ابديت لي اللست فيو////////////////////////////////////////
          onRecordCreated() {
              this.loadRecords();// هنا ناديت الداله البتعمل تحديث لي اللست فيو
             this.state.showCreateForm = false;//كدا قفلت الفورم
          }
}


registry.category("actions").add("app_two.action_list_view",ListViewAction);//menu property owl الفي الproperty view xml  في ال tagي دا البمررو لي ال