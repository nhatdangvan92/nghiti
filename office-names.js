const OFFICE_NAMES=['Chị Hạnh Kế toán','Anh Minh IT','Chị Lan Nhân sự','Anh Tuấn Kỹ thuật','Chị Vy Hành chính','Anh Nam Thiết kế','Chị Mai Marketing','Anh Phúc Dự toán','Chị Linh Mua hàng','Anh Hùng QS','Chị Thảo QA/QC','Anh Khoa Văn phòng'];
function officeNamePicker(start=Math.floor(Math.random()*OFFICE_NAMES.length)){let i=start;return ()=>OFFICE_NAMES[i++%OFFICE_NAMES.length]}
if(typeof module!=='undefined'&&module.exports)module.exports={OFFICE_NAMES,officeNamePicker};
