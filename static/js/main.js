document.addEventListener('DOMContentLoaded', function(){
  // set year in footers
  const y = new Date().getFullYear();
  document.getElementById('year')?.textContent = y;
  document.getElementById('year2')?.textContent = y;
  document.getElementById('year3')?.textContent = y;

  // basic form validation UX enhancements
  const bookingForm = document.getElementById('bookingForm');
  if(bookingForm){
    bookingForm.addEventListener('submit', function(e){
      const name = this.name.value.trim();
      const from = this.source.value.trim();
      const to = this.destination.value.trim();
      if(!name || !from || !to){
        alert('Please fill all booking fields.');
        e.preventDefault();
      }
    })
  }

  const searchForm = document.getElementById('searchForm');
  if(searchForm){
    searchForm.addEventListener('submit', function(e){
      const p = this.pnr.value.trim();
      if(!p || isNaN(p) || p.length < 6){
        alert('Enter a valid 6-digit PNR.');
        e.preventDefault();
      }
    })
  }
});

function goBack(){ window.location = '/'; }
