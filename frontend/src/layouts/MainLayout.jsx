import Sidebar from "./Sidebar";
import Navbar from "./Navbar";
import { Outlet } from "react-router-dom";

function MainLayout() {

  return (

    <div
      style={{
        display:"flex",
        minHeight:"100vh",
        width:"100%",
        overflow:"hidden",
        background:"#F5F7FB",
      }}
    >


      {/* SIDEBAR */}

      <Sidebar />



      {/* MAIN AREA */}

      <div
        style={{
          flex:1,
          minWidth:0,
          display:"flex",
          flexDirection:"column",
          height:"100vh",
        }}
      >


        <Navbar />


        <main
          style={{

            flex:1,

            minWidth:0,

            overflowY:"auto",

            overflowX:"hidden",

            padding:0,

            background:"#F5F7FB",

          }}
        >

          <Outlet />

        </main>


      </div>


    </div>

  );

}


export default MainLayout;